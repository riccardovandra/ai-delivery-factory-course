# Portable Meta Builder

This starter-kit adaptation creates independent delivery step skills and one orchestration skill from the setup interview's agreed unit requirements. It does not include the personal Meta Builder's hooks, automatic retrospectives, external model services, branding, or global registry.

## Use

Run `/meta-builder` after setup has written `workspace/setup/unit-spec.md`. Existing decisions are reused. Missing essential requirements remain visible. Generated instructions live in `.agents/skills/`; build records live in `workspace/setup/builds/<unit>/`; business knowledge remains under `context/`.

## Check

Run `python3 .agents/skills/meta-builder/scripts/validate.py --root .` from the kit root to check bundled skill structure. Add `--manifest workspace/setup/builds/<unit>/manifest.json` to check a particular generated build and its input/output contracts and dependencies. Python 3 is the only requirement; no installation is performed.

The validator accepts the restricted frontmatter format used by these templates, not arbitrary YAML. It checks local Markdown links and backticked relative file references when they resolve from a skill's directory. Kit-root and generated-skill references must also be listed in the manifest. Structural checks cannot establish factual accuracy, correct agent behavior, or compatibility with every host.

## Validation levels

Keep draft written, structural checks passed, local behavior checked, and live operation tested separate. Use synthetic fixtures only in the build work directory. Check independent invocation, missing inputs, human decisions where applicable, and resumption. Do not test by sending messages or changing external systems.

## Local inventory

The local `.agents/meta-builder/registry.json` records generated skill names, paths, unit, kind, version, source requirements, status, and limitations. Preserve unrelated entries. The threshold metadata is retained for compatibility; this adaptation does not count sessions or trigger automatic reviews.

## Maintenance

Edit durable requirements first when the process changes, then request the affected skill changes. Inspect the generated differences and repeat the checks affected by the change. Prime and done are invoked instructions; they cannot guarantee execution after an abrupt application shutdown.

## Process map and build workers

The process-building skill list determines what gets built. When setup supplies `workspace/setup/process-map.json`, its blocks show inputs, actions, outputs, checks, files, current AI Matrix mode, and the response expected from the user. Generated skills must match it; the map is not a separate process definition.

Where the host supports subagents, one worker owns each independent step skill. The coordinator checks their contracts before building orchestration, and a separate validator reviews the result. Workers do not share file ownership. Unavailable subagent tools trigger a disclosed sequential fallback; unavailable independent validation is reported.

After building, generated references and validation status are reflected in the map and its visual preview is refreshed through setup's process-preview module. This shows the actual skills that were produced without silently changing the agreed process.
