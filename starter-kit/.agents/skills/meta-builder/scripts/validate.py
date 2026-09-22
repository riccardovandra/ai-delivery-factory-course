"""Validate portable kit skill structure without third-party dependencies."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def validate(root: Path, manifest: str | None = None) -> list[str]:
    """Return structural defects within a kit and optional generated build."""
    root = root.resolve()
    errors: list[str] = []

    def resolve(value: object) -> Path | None:
        if not isinstance(value, str) or not value.strip():
            errors.append(f"Invalid path: {value!r}")
            return None
        path = (root / value).resolve()
        if Path(value).is_absolute() or not path.is_relative_to(root):
            errors.append(f"Path escapes kit or is absolute: {value}")
            return None
        if not path.is_file():
            errors.append(f"Missing file: {value}")
            return None
        return path

    paths = sorted((root / '.agents/skills').glob('*/SKILL.md'))
    if manifest:
        target = resolve(manifest)
        if target is None:
            return errors
        try:
            data = json.loads(target.read_text())
        except (ValueError, OSError) as exc:
            return [f"Invalid manifest: {exc}"]
        if not isinstance(data, dict):
            return ['Manifest must be an object']
        if not isinstance(data.get('unit'), str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', data['unit']):
            errors.append('Manifest needs a unit slug')
        requirements = data.get('requirements')
        if not isinstance(requirements, list) or not requirements:
            errors.append('Manifest needs nonempty requirements')
        else:
            for value in requirements:
                resolve(value)
        rows = data.get('skills')
        if not isinstance(rows, list) or not rows:
            return errors + ['Manifest needs nonempty skills']
        paths = []
        seen: set[str] = set()
        kinds: list[str] = []
        for row in rows:
            if not isinstance(row, dict):
                errors.append('Skill entry must be an object')
                continue
            name = row.get('name')
            if not isinstance(name, str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name):
                errors.append('Skill entry needs a valid name')
                continue
            if name in seen:
                errors.append(f'Duplicate name: {name}')
            kind = row.get('kind')
            if kind not in ('step', 'orchestrator'):
                errors.append(f'{name}: invalid kind')
            kinds.append(kind)
            for field in ('inputs', 'outputs', 'references'):
                values = row.get(field)
                if not isinstance(values, list) or not values or any(not isinstance(v, str) or not v.strip() for v in values):
                    errors.append(f'{name}: missing or invalid {field}')
                elif field == 'references':
                    for value in values:
                        resolve(value)
            deps = row.get('depends_on')
            if not isinstance(deps, list) or any(not isinstance(d, str) or d not in seen for d in deps):
                errors.append(f'{name}: dependencies must name earlier skills')
            seen.add(name)
            path = resolve(row.get('path'))
            if path:
                if path != root / '.agents/skills' / name / 'SKILL.md':
                    errors.append(f'{name}: path does not match skill name')
                paths.append(path)
        if kinds.count('orchestrator') != 1 or kinds[-1:] != ['orchestrator'] or 'step' not in kinds:
            errors.append('Manifest requires steps followed by one orchestrator')
    if not paths:
        errors.append('No skills found')
    for path in paths:
        text = path.read_text()
        label = str(path.relative_to(root))
        lines = text.splitlines()
        if not lines or lines[0] != '---' or '---' not in lines[1:]:
            errors.append(f'{label}: malformed frontmatter delimiters')
            continue
        end = lines.index('---', 1)
        fields: dict[str, str] = {}
        nested = False
        block = False
        for line in lines[1:end]:
            if not line.strip():
                continue
            if '\t' in line:
                errors.append(f'{label}: tabs in frontmatter')
            if line.startswith('  ') and (nested or block):
                if nested and not re.fullmatch(r'  [a-z][a-z0-9-]*:.*', line):
                    errors.append(f'{label}: malformed metadata')
                continue
            match = re.fullmatch(r'([a-z][a-z0-9-]*):\s*(.*)', line)
            if not match:
                errors.append(f'{label}: malformed frontmatter field')
                continue
            key, value = match.groups()
            if key in fields:
                errors.append(f'{label}: duplicate field {key}')
            fields[key] = value
            nested = key == 'metadata' and not value
            block = value in ('>', '|', '>-', '|-')
            if not value and not nested:
                errors.append(f'{label}: empty field {key}')
            if value.startswith(('"', "'")) and (len(value) < 2 or value[-1] != value[0]):
                errors.append(f'{label}: unclosed quote in {key}')
        name = fields.get('name', '').strip('\"\'')
        if name != path.parent.name or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name):
            errors.append(f'{label}: invalid name')
        if not fields.get('description'):
            errors.append(f'{label}: missing description')
        for heading in ('Purpose', 'Workflow', 'Report'):
            if f'## {heading}' not in lines:
                errors.append(f'{label}: missing {heading}')
        if re.search(r'\{\{[^}]+\}\}', text):
            errors.append(f'{label}: unresolved placeholder')
        refs = re.findall(r'\]\(([^)]+)\)', text)
        refs += re.findall(r'`((?:modules|templates|scripts|docs|\.\./)[^`\s]+\.[a-z]+)`', text)
        for ref in refs:
            if '://' in ref or ref.startswith('#'):
                continue
            candidate = (path.parent / ref.split('#')[0]).resolve()
            if not candidate.is_relative_to(root) or not candidate.exists():
                errors.append(f'{label}: missing or escaping reference {ref}')
    registry = root / '.agents/meta-builder/registry.json'
    if registry.exists():
        try:
            if not isinstance(json.loads(registry.read_text()), dict):
                errors.append('Registry must be a JSON object')
        except ValueError:
            errors.append('Registry is invalid JSON')
    return errors


def main() -> int:
    """Run validation and report an honest structural result."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', required=True, type=Path)
    parser.add_argument('--manifest')
    args = parser.parse_args()
    errors = validate(args.root, args.manifest)
    for error in errors:
        print(f'ERROR: {error}')
    if not errors:
        print('Structural checks passed. Agent behavior and live operation remain separate checks.')
    return bool(errors)


if __name__ == '__main__':
    raise SystemExit(main())
