#!/usr/bin/env python3
"""Validate a process map and render a standalone HTML preview."""

import argparse
import html
import json
from pathlib import Path

MODES = {"Automate", "Gate", "Assist", "Delegate", "Needs checking"}


def require_text(value: object, location: str) -> str:
    """Require a nonempty string with a useful validation location."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{location}: expected nonempty text")
    return value


def text_list(value: object, location: str, allow_empty: bool = False) -> list:
    """Require an array of nonempty strings."""
    if not isinstance(value, list) or (not value and not allow_empty):
        raise ValueError(f"{location}: expected {'an' if allow_empty else 'a nonempty'} array")
    for item in value:
        require_text(item, location)
    return value


def validate(data: object) -> dict:
    """Validate required fields, mode choices, and dependency graph."""
    if not isinstance(data, dict):
        raise ValueError("map: expected an object")
    require_text(data.get("title"), "title")
    steps = data.get("steps")
    if not isinstance(steps, list) or not steps:
        raise ValueError("steps: expected a nonempty array")
    ids = set()
    for number, step in enumerate(steps, 1):
        where = f"step {number}"
        if not isinstance(step, dict):
            raise ValueError(f"{where}: expected an object")
        for field in ("id", "title", "skill", "user_response", "human_decision"):
            require_text(step.get(field), f"{where}.{field}")
        if "validation_status" in step:
            require_text(step["validation_status"], f"{where}.validation_status")
        if step["id"] in ids:
            raise ValueError(f"duplicate step ID: {step['id']}")
        ids.add(step["id"])
        for field in ("current_mode", "potential_mode"):
            if not isinstance(step.get(field), str) or step[field] not in MODES:
                raise ValueError(f"{where}.{field}: unknown mode")
        for field in ("inputs", "actions", "outputs"):
            text_list(step.get(field), f"{where}.{field}")
        text_list(step.get("depends_on"), f"{where}.depends_on", True)
        text_list(step.get("implementation_files"), f"{where}.implementation_files",
                  step["current_mode"] not in {"Automate", "Gate"})
        checks = step.get("checks")
        if not isinstance(checks, list) or not checks:
            raise ValueError(f"{where}.checks: expected a nonempty array")
        for check in checks:
            if not isinstance(check, dict):
                raise ValueError(f"{where}.checks: expected objects")
            for field in ("criterion", "pass", "fail"):
                require_text(check.get(field), f"{where}.checks.{field}")
    graph = {step["id"]: step["depends_on"] for step in steps}
    for key, dependencies in graph.items():
        if len(dependencies) != len(set(dependencies)):
            raise ValueError(f"{key}: duplicate dependency")
        for dependency in dependencies:
            if dependency not in ids:
                raise ValueError(f"{key}: unknown dependency {dependency}")
    completed = set()
    while len(completed) < len(graph):
        ready = {key for key, deps in graph.items()
                 if key not in completed and all(dep in completed for dep in deps)}
        if not ready:
            raise ValueError("dependencies contain a cycle")
        completed.update(ready)
    return data


def escape(value: str) -> str:
    """Escape untrusted map text for HTML display."""
    return html.escape(value, quote=True)


def listing(title: str, values: list) -> str:
    """Render a labeled text list without interpreting links or markup."""
    content = "".join(f"<li>{escape(value)}</li>" for value in values)
    return f"<h3>{title}</h3><ul>{content}</ul>" if values else ""


def render(data: dict) -> str:
    """Render validated process blocks with accessible native disclosure controls."""
    blocks = []
    overview = []
    for number, step in enumerate(data["steps"], 1):
        overview.append(f"<a href='#step-{number}'>{number}. {escape(step['title'])}"
                        f"<small>{escape(step['current_mode'])}</small></a>")
        dependencies = ", ".join(step["depends_on"]) or "Entry step"
        checks = "".join(
            f"<li><strong>{escape(c['criterion'])}</strong>"
            f"<p>Pass: {escape(c['pass'])}</p><p>Fail: {escape(c['fail'])}</p></li>"
            for c in step["checks"])
        blocks.append(
            f"<article id='step-{number}'><h2>{number}. {escape(step['title'])}</h2>"
            f"<p><strong>ID:</strong> {escape(step['id'])} &middot; "
            f"<strong>Skill:</strong> {escape(step['skill'])}</p>"
            f"<p class='mode'>Current: {escape(step['current_mode'])} &middot; "
            f"Potential: {escape(step['potential_mode'])}</p>"
            f"<p><strong>Validation:</strong> {escape(step.get('validation_status', 'Draft; not behavior-tested'))}</p>"
            f"<p><strong>Depends on:</strong> {escape(dependencies)}</p>"
            + listing("Inputs", step["inputs"])
            + listing("Outputs", step["outputs"])
            + "<details><summary>Actions, validity checks, and human decisions</summary>"
            + listing("Internal actions", step["actions"])
            + f"<h3>Acceptance and validity checks</h3><ul>{checks}</ul>"
            + listing("Implementation files or code", step["implementation_files"])
            + f"<h3>User-facing response</h3><p>{escape(step['user_response'])}</p>"
            + f"<h3>Human decision</h3><p>{escape(step['human_decision'])}</p>"
            + "</details></article>")
    return """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>""" + escape(data["title"]) + """</title><style>
body{font:17px/1.55 system-ui,sans-serif;background:#f3f5f8;color:#172033;margin:0}
main{max-width:960px;margin:auto;padding:32px 20px}h1{line-height:1.15}
article{background:white;border:1px solid #ccd3df;border-radius:12px;padding:24px;margin:24px 0}
h2{margin-top:0}h3{font-size:1rem;margin-bottom:6px}p{overflow-wrap:anywhere}
li{margin:6px 0;overflow-wrap:anywhere}.mode{background:#e8eef9;padding:10px;border-radius:6px}
summary{cursor:pointer;font-weight:650;padding:10px 0}summary:focus-visible{outline:3px solid #315db2}
details{border-top:1px solid #d9dfe8;margin-top:18px}li p{margin:4px 0}
nav{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:12px}
nav a{padding:16px;background:#e8eef9;border:1px solid #bac9e3;border-radius:8px;color:#173c7a;text-decoration:none;overflow-wrap:anywhere}
nav a:focus-visible{outline:3px solid #315db2}small{display:block;margin-top:8px;color:#172033}
article{scroll-margin-top:16px}h2{overflow-wrap:anywhere}
@media print{body{background:white}article{break-inside:avoid}}
</style></head><body><main><h1>""" + escape(data["title"]) + """</h1>
<p>Process blocks with explicit dependencies. Current and potential modes are separate.
This preview does not execute steps or certify business correctness.</p><nav aria-label='Process overview'>""" + "".join(overview) + "</nav>" + "".join(blocks) + "</main></body></html>"


def main() -> None:
    """Read explicit input and write only the explicit HTML output path."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        if args.input.resolve() == args.output.resolve():
            raise ValueError("input and output must be different files")
        data = validate(json.loads(args.input.read_text(encoding="utf-8")))
        args.output.write_text(render(data), encoding="utf-8")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Process preview failed: {error}\n")
    print(f"Saved process preview: {args.output}")


if __name__ == "__main__":
    main()
