# Context Update: How It Works

Context-update compares durable new information with existing knowledge. It runs for an update request, a handoff from done, or /context-update and returns accepted changes and pending decisions.

## Overview

Context-update compares durable new information with existing knowledge. It runs for an update request, a handoff from done, or /context-update and returns accepted changes and pending decisions. The workflow follows the shared context and state contract instead of imposing a preset business or client folder structure.

## Primitive Decision

| Primitive | Type | Why |
|-----------|------|-----|
| `context-update` | Skill (single-file) | Reusable workflow with explicit inputs, decisions, and outputs. |

## File and Directory Layout

```text
.agents/skills/context-update/
    SKILL.md                 # workflow and operating constraints
    docs/
        BUILD-DOC.md         # this document
        build-doc.html       # rendered documentation
```

## Orchestrator: SKILL.md Flow

1. Read the candidate evidence and relevant existing context.
2. Classify duplicates, additions, corrections, dated changes, and unresolved conflicts; apply authorized clear changes.
3. Update current views and history, flag affected active work, and report unresolved items.

The skill needs Read and write access to relevant context, history, and affected work state.

## Data Contracts

Follow .agents/context-contract.md for current pages, workspace/context/changes.md, and workspace/context/pending.md. The authoritative shared definitions are in `.agents/context-contract.md`.

## Anti-Patterns to Avoid

- Newer information does not automatically win. Future-effective changes must not replace facts that still apply today.
- Do not claim unperformed checks, unknown source contents, or failed writes as completed work.

## Additional Notes

- This skill is part of a portable starter-kit draft. Structural checks, local behavioral walkthroughs, and live operation are separate validation stages.
- The retrospective threshold is 3; this copy does not modify a global registry.
