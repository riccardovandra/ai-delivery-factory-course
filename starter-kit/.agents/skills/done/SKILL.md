---
name: done
description: Saves conversation progress and routes durable changes into context. Use when closing a conversation or invoking '/done'.
metadata:
  version: "1.0"
  threshold: 3
  creation-date: 2026-09-21
  last-revision-date: 2026-09-21
  build-doc: docs/build-doc.html
---

# Done

## Purpose

Save enough progress for the next conversation to resume accurately. Reconcile durable knowledge separately from temporary work and preserve unresolved decisions.

## Instructions

- Close the conversation without assuming the delivery unit is complete.
- Save only meaningful changes; repeated invocation must not duplicate history or progress entries.
- Preserve unrelated edits by rereading files before changing them.
- Distinguish completed external actions from plans and uncertain outcomes.
- Report failed writes honestly. Do not promise capture after an abrupt session termination.

## Context Map

- `../../context-contract.md` (read): state, evidence, and deduplication rules.
- `../context-update/SKILL.md` (read and follow for durable candidates): reconciliation workflow.
- Kit-root `workspace/index.md` and selected state (read+write): active work and checkpoints.
- Kit-root `workspace/setup/state.md` (read+write during setup): interview progress.
- Kit-root `workspace/sessions/<session-id>.md` (read+write for general conversations): session checkpoint.

## Workflow

1. Resolve the kit root and read its operating instructions and shared contract. Identify the current setup, delivery, or general conversation. Ask one focused question only if a write would otherwise target ambiguous work or scope.
2. Read the existing state. Record completed work, output links, confirmed decisions, separate proposals, blockers, unresolved external-action outcomes, and the exact next action. Keep approvals tied to identifiable artifact revisions. Preserve earlier unresolved items unless this conversation resolves them.
3. For setup, update its existing checkpoint. For selected delivery, update its indexed state. For a general conversation, create or update a session checkpoint using a stable available session identifier; if unavailable, choose a unique dated identifier and reuse it on repeated close. Index it as a conversation, never as fictitious delivery work.
4. Identify durable candidate facts, corrections, decisions, or procedural problems from this conversation. Exclude repeated statements, temporary brainstorming, and output drafts. For each candidate retain scope, exact supporting statement or source, known effective date, and the user's authorization if given.
5. Follow context-update for those candidates. If a human decision is unavailable, preserve the proposal as pending rather than blocking the checkpoint or silently promoting it. Do not create a new decision gate for explicit authorized corrections.
6. Verify that saved state reflects the latest work and record any context-update result that affects resumption. If a write fails, report the exact unsaved content and target so it can be recovered.

## Report

State what progress was saved, what durable context changed, and what remains pending. Give the next action. If nothing changed since the previous close, say so without writing duplicate records.
