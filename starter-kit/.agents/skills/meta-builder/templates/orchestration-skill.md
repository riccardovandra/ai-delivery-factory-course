---
name: run-{{unit}}
description: Runs {{unit-purpose}} through its defined steps. Use when the user says '/run-{{unit}}'.
metadata:
  version: "1.0"
  creation-date: {{date}}
  last-revision-date: {{date}}
---

# Run {{unit-title}}

## Purpose

{{unit-output-and-purpose}}

## Instructions

- Follow `.agents/context-contract.md` from the kit root.
- Require {{run-inputs}} and produce {{run-outputs}}.
- Respect human decisions: {{decision-boundaries}}.
- Recheck affected completed work after input or context changes. Preserve unrelated edits.
- Never repeat an external action whose outcome is uncertain; reconcile evidence first.

## Context Map

- {{context-and-step-skill-references}}

## Workflow

1. Invoke prime or follow `.agents/skills/prime/SKILL.md`. Select the exact unit and client or internal scope. For new authorized work, create `workspace/<work-id>/state.md` and index it in `workspace/index.md`; otherwise read existing state.
2. Resume from the next valid action after checking inputs, accepted outputs, and approvals tied to identifiable artifact revisions.
3. Execute this ordered sequence through the independent step skills: {{ordered-step-sequence}}. Verify each output against its acceptance criteria before handing it onward.
4. Save state after meaningful progress and before each human decision pause. Record pending decisions, blockers, and the next action; preserve independent progress.
5. Check {{unit-acceptance-criteria}}. Record completion only when the criteria hold.
6. Invoke done or follow `.agents/skills/done/SKILL.md` before closing the conversation. Saving checkpoints during execution does not depend on this final invocation.

## Report

Link deliverables and state. Identify completed checks, unresolved work, and any human decision needed.
