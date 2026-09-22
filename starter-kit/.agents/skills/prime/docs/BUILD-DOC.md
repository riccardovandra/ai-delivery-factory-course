# Prime: How It Works

Prime loads the current scope and saved progress when a conversation or process starts, or when the user invokes /prime. It returns relevant context and the next action without changing files.

## Overview

Prime loads the current scope and saved progress when a conversation or process starts, or when the user invokes /prime. It returns relevant context and the next action without changing files. The workflow follows the shared context and state contract instead of imposing a preset business or client folder structure.

## Primitive Decision

| Primitive | Type | Why |
|-----------|------|-----|
| `prime` | Skill (single-file) | Reusable workflow with explicit inputs, decisions, and outputs. |

## File and Directory Layout

```text
.agents/skills/prime/
    SKILL.md                 # workflow and operating constraints
    docs/
        BUILD-DOC.md         # this document
        build-doc.html       # rendered documentation
```

## Orchestrator: SKILL.md Flow

1. Read operating instructions, context map, and work index.
2. Resolve exact unit and scope, then load only relevant pages and saved state.
3. Surface relevant conflicts or gaps and report the next action.

The skill needs Read, Grep, and Glob only.

## Data Contracts

context/index.md selects knowledge; workspace/index.md selects active work. Prime reads but never creates their entries. The authoritative shared definitions are in `.agents/context-contract.md`.

## Anti-Patterns to Avoid

- Do not guess among clients or use pending statements as confirmed facts.
- Do not claim unperformed checks, unknown source contents, or failed writes as completed work.

## Additional Notes

- This skill is part of a portable starter-kit draft. Structural checks, local behavioral walkthroughs, and live operation are separate validation stages.
- The retrospective threshold is 3; this copy does not modify a global registry.
