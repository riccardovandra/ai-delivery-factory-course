# Setup: How It Works

Explicit /setup invocation builds agent instructions, organizes context, creates delivery skills through Meta Builder, and connects the required tools. Progress is saved after meaningful answers so setup can resume.

## Overview

The setup interview produces AGENTS.md using three parts: workspace purpose, how to work with the user, and how to communicate with the user. It then creates context, defines the unit, builds its delivery skills, and connects the tools those skills need. The workflow follows the shared context and state contract instead of imposing a preset business or client folder structure.

## Primitive Decision

| Primitive | Type | Why |
|-----------|------|-----|
| `setup` | Skill (multi-file) | Reusable workflow with explicit inputs, decisions, and outputs. |

## File and Directory Layout

```text
.agents/skills/setup/
    SKILL.md                 # workflow and operating constraints
    modules/
        platform-check.md    # platform and AGENTS.md verification
        agent-instructions.md # root operating instructions
        context-building.md  # context interview
        process-building.md  # unit and build handoff
        process-preview.md   # process map contract
        connect-tools.md     # tool lookup, connection, and verification
        workspace-architecture.md # delivery structure menu and naming convention
    scripts/
        render_process.py    # standalone HTML renderer
    docs/
        BUILD-DOC.md         # this document
        build-doc.html       # rendered documentation
```

## Orchestrator: SKILL.md Flow

1. Read the initial platform selection and verify AGENTS.md loading; resume saved setup state.
2. Collect introductory answers and build root agent instructions using the user's operating framework.
3. Run context-building and process-building, then render the process blocks.
4. Connect the tools each step needs: look them up in the platform's connector or plugin directory, guide the user through connecting, fall back to a custom connector or Printing Press, and verify with read-only checks.
5. Choose the workspace architecture that fits the defined unit, then hand bounded skill assignments to Meta Builder subagents and refresh the preview after building.
6. Refresh instruction links and the process preview, check readiness, and save the next action.

The skill needs Read and write access to kit files; Python 3 for the dependency-free preview renderer; Meta Builder and its available build tools for delivery skills.

## Scripts

- `scripts/render_process.py` reads the explicitly supplied process-map JSON and writes standalone HTML to the explicitly supplied output path. It validates required fields, modes, and dependencies; escapes all supplied text; and runs no generated code or external resources.

## Data Contracts

The setup state lives in workspace/setup/state.md. Durable unit context lives under context/unit/; workspace/setup/unit-spec.md links it as a build handoff. Tool connection status and verification live in workspace/setup/tool-connections.md without credentials. `modules/workspace-architecture.md` defines workspace/setup/architecture.json, the chosen skeleton and naming convention that every work path is derived from. `modules/process-preview.md` defines workspace/setup/process-map.json, rendered to workspace/setup/process-map.html. Each block records inputs, actions, outputs, checks with pass/fail behavior, current and potential modes, dependencies, implementation files, and human response/decision. The authoritative shared definitions are in `.agents/context-contract.md`.

## Anti-Patterns to Avoid

- Do not equate generated drafts with working delivery skills. Required access and behavior checks determine readiness.
- Do not claim unperformed checks, unknown source contents, or failed writes as completed work.

## Additional Notes

- This skill is part of a portable starter-kit draft. Structural checks, local behavioral walkthroughs, and live operation are separate validation stages.
- Process maps allow `Needs checking` for unresolved matrix assignments. Each block displays `validation_status`, defaulting to `Draft; not behavior-tested`; refresh it only with observed checks and their limits.
- The retrospective threshold is 3; this copy does not modify a global registry.

- First use starts from the included `.agents/skills/setup/SKILL.md`. Platform selection is the initial module, separate from the business interview. All five skills are already present; `.claude` links to `.agents`. The kit creates no CLAUDE.md.
