# Done: How It Works

Done saves the conversation checkpoint when closing or when the user invokes /done. Durable changes pass through context-update while temporary work stays in workspace state.

## Overview

Done saves the conversation checkpoint when closing or when the user invokes /done. Durable changes pass through context-update while temporary work stays in workspace state. The workflow follows the shared context and state contract instead of imposing a preset business or client folder structure.

## Primitive Decision

| Primitive | Type | Why |
|-----------|------|-----|
| `done` | Skill (single-file) | Reusable workflow with explicit inputs, decisions, and outputs. |

## File and Directory Layout

```text
.agents/skills/done/
    SKILL.md                 # workflow and operating constraints
    docs/
        BUILD-DOC.md         # this document
        build-doc.html       # rendered documentation
```

## Orchestrator: SKILL.md Flow

1. Resolve the active setup, delivery, or general conversation and read its checkpoint.
2. Save completed work, decisions, outputs, blockers, and the next action.
3. Route durable candidates through context-update, then report saved and pending work.

The skill needs Read and write access to kit files and the context-update workflow.

## Data Contracts

Use setup state during setup, indexed work state for delivery, or workspace/sessions/<session-id>.md for a general conversation. The authoritative shared definitions are in `.agents/context-contract.md`.

## Anti-Patterns to Avoid

- Repeated closure must not duplicate history. An abrupt termination does not trigger an automatic close hook.
- Do not claim unperformed checks, unknown source contents, or failed writes as completed work.

## Additional Notes

- This skill is part of a portable starter-kit draft. Structural checks, local behavioral walkthroughs, and live operation are separate validation stages.
- The retrospective threshold is 3; this copy does not modify a global registry.
