#!/usr/bin/env python3
"""Render a skill's BUILD-DOC.md into a branded build-doc.html.

Deterministic markdown -> HTML for the meta-builder documentation layer. This
documents a skill that already exists: what it is, how it is laid out, how it
runs. No model in the loop, so the same BUILD-DOC.md always produces
byte-identical HTML. Stdlib only.

Usage:
    uv run render_build_doc.py <skill-dir>
        reads  <skill-dir>/docs/BUILD-DOC.md
        writes <skill-dir>/docs/build-doc.html
        skill name = basename(skill-dir)

    uv run render_build_doc.py --in <md> --out <html> [--name <label>]
        explicit paths (for fixtures and standalone docs)

    add --check to re-render to memory and diff against the existing HTML
        instead of writing; exits 1 on drift. For drift detection in hooks/CI.

The renderer is intentionally coupled to build-doc-template.md: it keys off
known section headings to pick components (Primitive Decision table -> compare
card, Orchestrator flow -> numbered circles, Anti-Patterns -> red cards).
Unknown sections render as default markdown.
"""

import argparse
import html as _html
import re
import sys
from pathlib import Path

# --- Brand shell (CSS + scripts lifted verbatim from the idea-lab spec.html) ---

STYLE = """
  :root, :root[data-theme="light"] {
    --bg: #F7F8FB; --paper: #FFFFFF; --ink: #14131B;
    --primary: #4D79D8; --primary-d: #3A5FB5; --primary-l: #7BA3E8;
    --tint: #DBE5F7; --support: #6B8BC4;
    --g100: #EFF1F5; --g200: #E4E7ED; --g300: #CDD2DB; --g500: #6B7280; --g700: #2D3038;
    --border: rgba(20,19,27,0.08); --border-strong: rgba(20,19,27,0.18);
    --shadow-sm: 0 1px 2px rgba(20,19,27,.06), 0 1px 3px rgba(20,19,27,.04);
    --shadow-md: 0 4px 12px rgba(20,19,27,.06), 0 2px 4px rgba(20,19,27,.04);
    --code-bg: #EFF1F5; --code-ink: #2D3038;
    --warn: #B47815; --warn-bg: #FCEFD3; --danger: #C53939; --danger-bg: #FADBDB;
    --ok: #2E7D54; --ok-bg: #DCF0E4;
    --glass-bg: rgba(247,248,251,.85);
    color-scheme: light;
  }
  :root[data-theme="dark"] {
    --bg: #09090F; --paper: #14131B; --ink: #F7F7F7;
    --primary: #4D79D8; --primary-d: #7BA3E8; --primary-l: #7BA3E8;
    --tint: #1B2540; --support: #C8D1D3;
    --g100: #1A1A24; --g200: #22222E; --g300: #2E2E3C; --g500: #8B8E97; --g700: #C8D1D3;
    --border: rgba(255,255,255,0.10); --border-strong: rgba(255,255,255,0.22);
    --shadow-sm: 0 1px 2px rgba(0,0,0,.40), 0 1px 3px rgba(0,0,0,.30);
    --shadow-md: 0 4px 12px rgba(0,0,0,.40), 0 2px 4px rgba(0,0,0,.30);
    --code-bg: #1A1A24; --code-ink: #C8D1D3;
    --warn: #E0A84A; --warn-bg: #2C2410; --danger: #E26B6B; --danger-bg: #2E1616;
    --ok: #5FB98A; --ok-bg: #14271C;
    --glass-bg: rgba(9,9,15,.80);
    color-scheme: dark;
  }
  :root {
    --heading: 'Montserrat', system-ui, sans-serif;
    --body: 'Inter', system-ui, sans-serif;
    --mono: 'JetBrains Mono', ui-monospace, monospace;
  }

  * { box-sizing: border-box; }
  html { scroll-behavior: smooth; }
  body { margin: 0; background: var(--bg); color: var(--ink); font-family: var(--body); line-height: 1.6; -webkit-font-smoothing: antialiased; transition: background 200ms ease, color 200ms ease; }

  .topnav { position: sticky; top: 0; z-index: 10; background: var(--glass-bg); backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); border-bottom: 1px solid var(--border); padding: 14px 32px; display: flex; justify-content: space-between; align-items: center; }
  .brandmark { font-family: var(--heading); font-weight: 600; font-size: 13px; display: inline-flex; gap: 8px; align-items: center; }
  .brandmark .dot { width: 8px; height: 8px; border-radius: 50%; background: linear-gradient(135deg, var(--primary), var(--primary-l)); box-shadow: 0 0 0 2px var(--tint); }
  .toggle { font-family: var(--mono); font-size: 12px; color: var(--g700); background: var(--paper); border: 1px solid var(--border); border-radius: 999px; padding: 6px 14px; cursor: pointer; transition: all 150ms ease; }
  .toggle:hover { border-color: var(--primary); color: var(--primary); }
  .nav-right { display: flex; align-items: center; gap: 8px; }

  .wrap { max-width: 1000px; margin: 0 auto; padding: 56px 32px 110px; }
  .eyebrow { font-family: var(--mono); font-size: 12px; letter-spacing: 0.12em; text-transform: uppercase; color: var(--g500); margin-bottom: 14px; display: flex; align-items: center; gap: 12px; }
  .eyebrow::before { content: ""; width: 24px; height: 1.5px; background: var(--primary); }
  h1 { font-family: var(--heading); font-weight: 600; font-size: 40px; line-height: 1.1; letter-spacing: -0.018em; margin: 0 0 14px; max-width: 22ch; }
  .lead { font-size: 17px; color: var(--g700); max-width: 800px; margin: 0; }
  .lead a { color: var(--primary); }

  section { margin-top: 56px; }
  section h2 { font-family: var(--heading); font-weight: 600; font-size: 24px; margin: 0 0 14px; letter-spacing: -0.012em; }
  section h3 { font-family: var(--heading); font-weight: 600; font-size: 16px; margin: 24px 0 12px; color: var(--ink); }
  section p { font-size: 15px; color: var(--g700); margin: 0 0 14px; max-width: 820px; }
  section p code, section li code, section td code { font-family: var(--mono); font-size: 13px; background: var(--g100); padding: 1px 6px; border-radius: 3px; color: var(--primary-d); }

  .compare { background: var(--paper); border: 1px solid var(--border); border-radius: 14px; box-shadow: var(--shadow-sm); overflow: hidden; margin: 0 0 14px; }
  .compare table { width: 100%; border-collapse: collapse; font-size: 14px; }
  .compare th { font-family: var(--mono); font-size: 11px; text-transform: uppercase; letter-spacing: 0.08em; color: var(--g500); text-align: left; padding: 13px 18px; background: var(--g100); font-weight: 500; }
  .compare td { padding: 13px 18px; border-bottom: 1px solid var(--g100); color: var(--g700); vertical-align: top; }
  .compare tr:last-child td { border-bottom: none; }
  .compare td.name { font-family: var(--heading); font-weight: 600; font-size: 13.5px; color: var(--ink); }
  .compare td code { font-size: 12px; }

  .code { background: var(--code-bg); border: 1px solid var(--border); border-radius: 12px; padding: 18px 22px; overflow-x: auto; margin: 0 0 14px; }
  .code pre { margin: 0; font-family: var(--mono); font-size: 12.5px; line-height: 1.6; color: var(--code-ink); white-space: pre; }
  .code .c { color: var(--g500); }
  .code .k { color: var(--primary-d); }

  .agentcard { background: var(--paper); border: 1px solid var(--border); border-radius: 14px; box-shadow: var(--shadow-sm); padding: 22px 24px; margin: 0 0 16px; }
  .agentcard h3 { font-family: var(--mono); font-weight: 500; font-size: 14px; margin: 0 0 12px; color: var(--ink); }

  ol.flow { counter-reset: f; list-style: none; padding: 0; margin: 0 0 14px; display: grid; gap: 10px; }
  ol.flow li { counter-increment: f; background: var(--paper); border: 1px solid var(--border); border-radius: 10px; box-shadow: var(--shadow-sm); padding: 13px 18px 13px 50px; position: relative; font-size: 14px; color: var(--g700); }
  ol.flow li::before { content: counter(f); position: absolute; left: 14px; top: 12px; font-family: var(--mono); font-size: 12px; font-weight: 500; color: #FFFFFF; background: var(--primary); width: 24px; height: 24px; border-radius: 50%; display: flex; align-items: center; justify-content: center; }
  ol.flow strong { color: var(--ink); font-family: var(--heading); font-weight: 600; }

  ul.anti { list-style: none; padding: 0; margin: 0 0 14px; display: grid; gap: 8px; }
  ul.anti li { background: var(--paper); border: 1px solid var(--border); border-left: 3px solid var(--danger); border-radius: 10px; padding: 12px 16px; font-size: 14px; color: var(--g700); }
  ul.anti li b, ul.anti li strong { color: var(--ink); font-family: var(--heading); font-weight: 600; }

  ol.plain, ul.plain { margin: 0 0 14px; padding-left: 20px; }
  ol.plain li, ul.plain li { font-size: 14.5px; color: var(--g700); padding: 3px 0; }
  ol.plain strong, ul.plain strong { color: var(--ink); font-family: var(--heading); font-weight: 600; }

  @media (max-width: 720px) { h1 { font-size: 30px; } }
"""

TOGGLE_SCRIPT = """
  const root = document.documentElement;
  const btn = document.getElementById('themeToggle');
  function setTheme(t) { root.setAttribute('data-theme', t); btn.textContent = t === 'dark' ? 'Light' : 'Dark'; }
  btn.addEventListener('click', () => setTheme(root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark'));
"""

# --- em-dash strip (banned.md screen, prose only) ---


def strip_emdash(text: str) -> str:
    text = text.replace(" \u2014 ", ". ")
    text = text.replace("\u2014", ", ")
    return text


# --- inline formatting: **bold**, `code`, [text](url) ---

_LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
_BOLD = re.compile(r"\*\*([^*]+)\*\*")
_CODE = re.compile(r"`([^`]+)`")


def inline(text: str, strong_tag: str = "strong") -> str:
    text = strip_emdash(text)
    # Protect code spans from escaping/formatting by tokenizing first.
    codes = []

    def _stash(m):
        codes.append(m.group(1))
        return f"\x00CODE{len(codes) - 1}\x00"

    text = _CODE.sub(_stash, text)
    text = _html.escape(text, quote=False)
    text = _BOLD.sub(rf"<{strong_tag}>\1</{strong_tag}>", text)
    text = _LINK.sub(lambda m: f'<a href="{_html.escape(m.group(2), quote=True)}">{_html.escape(m.group(1), quote=False)}</a>', text)

    def _restore(m):
        return f"<code>{_html.escape(codes[int(m.group(1))], quote=False)}</code>"

    text = re.sub(r"\x00CODE(\d+)\x00", _restore, text)
    return text


# --- code block highlighting (directory roots .k, trailing # comments .c) ---

_COMMENT = re.compile(r"(\s{2,}#.*)$")


def render_code_line(line: str) -> str:
    esc = _html.escape(line, quote=False)
    stripped = line.strip()
    is_root = (
        stripped.endswith("/")
        and " " not in stripped
        and "#" not in stripped
        and stripped == line.lstrip()  # no indentation = a root path
    )
    if is_root:
        return f'<span class="k">{esc}</span>'
    m = _COMMENT.search(esc)
    if m:
        return esc[: m.start()] + f'<span class="c">{m.group(1)}</span>'
    return esc


# --- block parser -------------------------------------------------------------


def parse_blocks(lines):
    """Yield (kind, payload) blocks: para, h3, code, table, ol, ul."""
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("### "):
            yield ("h3", line[4:].strip())
            i += 1
        elif line.startswith("```"):
            buf = []
            i += 1
            while i < n and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1  # closing fence
            yield ("code", buf)
        elif line.lstrip().startswith("|") and i + 1 < n and re.match(r"^\s*\|?[\s:|-]+\|", lines[i + 1]):
            buf = []
            while i < n and lines[i].lstrip().startswith("|"):
                buf.append(lines[i].strip())
                i += 1
            yield ("table", buf)
        elif re.match(r"^\d+\.\s", line):
            buf = []
            while i < n and (re.match(r"^\d+\.\s", lines[i]) or (lines[i].startswith("   ") and lines[i].strip())):
                buf.append(lines[i])
                i += 1
            yield ("ol", buf)
        elif line.startswith("- ") or line.startswith("* "):
            buf = []
            while i < n and (lines[i].startswith("- ") or lines[i].startswith("* ") or (lines[i].startswith("  ") and lines[i].strip())):
                buf.append(lines[i])
                i += 1
            yield ("ul", buf)
        else:
            buf = []
            while i < n and lines[i].strip() and not lines[i].startswith(("#", "```", "- ", "* ")) and not re.match(r"^\d+\.\s", lines[i]) and not lines[i].lstrip().startswith("|"):
                buf.append(lines[i].strip())
                i += 1
            yield ("para", " ".join(buf))


def list_items(buf, ordered):
    """Collapse a raw list buffer into item strings (continuation lines joined)."""
    items = []
    pat = r"^\d+\.\s+" if ordered else r"^[-*]\s+"
    for ln in buf:
        if re.match(pat, ln):
            items.append(re.sub(pat, "", ln).strip())
        elif ln.strip() and items:
            items[-1] += " " + ln.strip()
    return items


# --- section rendering --------------------------------------------------------


def render_table(buf):
    rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in buf]
    header = rows[0]
    body = rows[2:]  # skip separator row
    out = ['<div class="compare"><table>']
    out.append("<thead><tr>" + "".join(f"<th>{inline(h)}</th>" for h in header) + "</tr></thead>")
    out.append("<tbody>")
    for r in body:
        cells = []
        for idx, c in enumerate(r):
            cls = ' class="name"' if idx == 0 else ""
            cells.append(f"<td{cls}>{inline(c)}</td>")
        out.append("<tr>" + "".join(cells) + "</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def render_code(buf):
    body = "\n".join(render_code_line(l) for l in buf)
    return f'<div class="code"><pre>{body}</pre></div>'


def render_section(heading, blocks):
    h = heading.lower()
    is_flow = "skill.md flow" in h or ("orchestrator" in h and "flow" in h)
    is_anti = "anti-pattern" in h or "gotcha" in h

    parts = [f"<h2>{inline(heading)}</h2>"]
    for kind, payload in blocks:
        if kind == "h3":
            parts.append(f"<h3>{inline(payload)}</h3>")
        elif kind == "para":
            parts.append(f"<p>{inline(payload)}</p>")
        elif kind == "code":
            parts.append(render_code(payload))
        elif kind == "table":
            parts.append(render_table(payload))
        elif kind == "ol":
            items = list_items(payload, ordered=True)
            cls = "flow" if is_flow else "plain"
            lis = "".join(f"<li>{inline(it)}</li>" for it in items)
            parts.append(f'<ol class="{cls}">{lis}</ol>')
        elif kind == "ul":
            items = list_items(payload, ordered=False)
            cls = "anti" if is_anti else "plain"
            lis = "".join(f"<li>{inline(it, strong_tag='b')}</li>" for it in items)
            parts.append(f'<ul class="{cls}">{lis}</ul>')
    return "<section>" + "".join(parts) + "</section>"


# --- top-level document -------------------------------------------------------


def render_document(md: str, name: str) -> str:
    lines = md.replace("\r\n", "\n").split("\n")

    # Title = first H1; lead = paragraph(s) until first H2.
    title = name
    i = 0
    while i < len(lines):
        if lines[i].startswith("# "):
            title = lines[i][2:].strip()
            i += 1
            break
        i += 1
    lead_lines = []
    while i < len(lines) and not lines[i].startswith("## "):
        if lines[i].strip():
            lead_lines.append(lines[i].strip())
        i += 1
    lead = inline(" ".join(lead_lines))

    # Split the rest into sections by H2.
    sections = []
    cur_head = None
    cur_lines = []
    while i < len(lines):
        if lines[i].startswith("## "):
            if cur_head is not None:
                sections.append((cur_head, cur_lines))
            cur_head = lines[i][3:].strip()
            cur_lines = []
        else:
            cur_lines.append(lines[i])
        i += 1
    if cur_head is not None:
        sections.append((cur_head, cur_lines))

    body = []
    for head, sl in sections:
        body.append(render_section(head, list(parse_blocks(sl))))

    eyebrow = strip_emdash(f"Documentation · {name}")
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{_html.escape(title)} · AI Delivery Factory</title>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<style>{STYLE}</style>
</head>
<body>

<div class="topnav">
  <span class="brandmark"><span class="dot"></span>AI Delivery Factory</span>
  <div class="nav-right">
    <button class="toggle" id="themeToggle">Dark</button>
  </div>
</div>

<main class="wrap">
  <div class="eyebrow">{_html.escape(eyebrow)}</div>
  <h1>{inline(title)}</h1>
  <p class="lead">{lead}</p>
  {''.join(body)}
</main>

<script>{TOGGLE_SCRIPT}</script>
</body>
</html>
"""


# --- CLI ----------------------------------------------------------------------


def main(argv=None):
    ap = argparse.ArgumentParser(description="Render BUILD-DOC.md to branded build-doc.html")
    ap.add_argument("skill_dir", nargs="?", help="skill directory containing docs/BUILD-DOC.md")
    ap.add_argument("--in", dest="in_path", help="explicit input markdown path")
    ap.add_argument("--out", dest="out_path", help="explicit output html path")
    ap.add_argument("--name", dest="name", help="label for the eyebrow/title fallback")
    ap.add_argument("--check", action="store_true", help="diff against existing HTML, do not write; exit 1 on drift")
    args = ap.parse_args(argv)

    if args.skill_dir:
        skill_dir = Path(args.skill_dir).expanduser().resolve()
        in_path = skill_dir / "docs" / "BUILD-DOC.md"
        out_path = skill_dir / "docs" / "build-doc.html"
        name = args.name or skill_dir.name
    elif args.in_path and args.out_path:
        in_path = Path(args.in_path).expanduser().resolve()
        out_path = Path(args.out_path).expanduser().resolve()
        name = args.name or in_path.parent.name
    else:
        ap.error("provide a <skill-dir>, or both --in and --out")

    if not in_path.exists():
        print(f"error: {in_path} not found", file=sys.stderr)
        return 2

    html_out = render_document(in_path.read_text(encoding="utf-8"), name)

    if args.check:
        existing = out_path.read_text(encoding="utf-8") if out_path.exists() else ""
        if existing != html_out:
            print(f"drift: {out_path} is out of date with {in_path.name}", file=sys.stderr)
            return 1
        print(f"ok: {out_path.name} matches {in_path.name}")
        return 0

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html_out, encoding="utf-8")
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
