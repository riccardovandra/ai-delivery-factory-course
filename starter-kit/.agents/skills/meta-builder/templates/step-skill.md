---
name: {{skill-name}}
description: {{what-it-does}}. Use when the user says '/{{skill-name}}'.
metadata:
  version: "1.0"
  creation-date: {{date}}
  last-revision-date: {{date}}
---

# {{step-title}}

## Purpose

{{output-and-purpose}}

## Instructions

- Require these inputs: {{input-contract}}.
- Apply these acceptance criteria: {{acceptance-criteria}}.
- Respect execution ownership and human decisions: {{matrix-assignment-and-boundaries}}.
- Use only available authorized tools: {{tools}}.
- Keep outputs and state in the selected workspace work folder.

## Context Map

- {{context-references}}

## Workflow

1. Invoke prime, or read and follow `.agents/skills/prime/SKILL.md` from the kit root. Confirm unit and scope, and check the required inputs. Ask for missing essentials without inventing them.
   Before writing outputs, reuse the work selected by orchestration or resume the matching indexed work. If running independently on an authorized new task, create a unique `workspace/<work-id>/state.md` and register its unit, scope, state path, and status in `workspace/index.md`. Ask only when the intended work or scope is ambiguous; do not ask again for authorization already given.
2. {{step-operation}}
3. {{decision-and-failure-behavior}}
4. Produce {{output-contract}} and check acceptance criteria. Record defects instead of treating incomplete work as accepted.
5. Return the handoff to orchestration. If running independently, save the selected work state and invoke done at conversation close, or follow `.agents/skills/done/SKILL.md` when no skill interface exists.

## Report

Link outputs, state whether acceptance checks passed, and identify the next step or required decision.
