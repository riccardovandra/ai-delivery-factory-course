---
name: context-update
description: Reconciles new information with existing context and preserves unresolved changes. Use when recording a durable change or invoking '/context-update'.
metadata:
  version: "1.0"
  threshold: 3
  creation-date: 2026-09-21
  last-revision-date: 2026-09-21
  build-doc: docs/build-doc.html
---

# Context Update

## Purpose

Compare new information with existing context before making it current. Preserve evidence, distinguish corrections from real changes, and keep uncertain claims separate from established facts.

## Instructions

- Follow explicit user instructions and existing authorization. Do not demand fresh approval for every unambiguous correction.
- Preserve uncertainty when authority, scope, meaning, or timing is ambiguous. A newer source does not automatically win.
- Keep current pages concise; preserve accepted meaning when consolidating them.
- Do not claim to detect real-world changes that were never supplied or observed.
- Reread targets before writing and preserve concurrent edits. Avoid duplicate history on repeated calls.

## Context Map

- `../../context-contract.md` (read): page format, evidence, changes, pending items, and affected-work rules.
- Kit-root `context/index.md` and relevant pages (read+write): current views and navigation.
- Kit-root `workspace/context/changes.md` (read+write as needed): accepted change history.
- Kit-root `workspace/context/pending.md` (read+write when scope is unresolved): unfiled proposals.
- Kit-root `workspace/index.md` and affected work state (read; state read+write): active assumptions requiring recheck.
- Kit-root `workspace/sources/` (read+write only for supplied authorized evidence): preserved support.

## Workflow

1. Resolve the kit root and read operating instructions and the shared contract. Obtain the candidate information, intended scope, supporting source or dated user statement, known effective date, and authorization. Do not invent missing evidence or dates.
2. Read context/index.md, find the relevant pages, and compare the candidate with existing current and pending statements. If scope cannot be safely resolved, save it in workspace/context/pending.md and index that file as pending; ask the precise question needed without inventing a client.
3. Classify the candidate as duplicate, addition, correction of an error, dated change to a formerly true fact, or unresolved conflict. Check related relevant pages for incompatible or dependent statements. Duplicate meaning needs no new current fact or history entry.
4. Apply unambiguous user-directed or already authorized changes. Keep other inferred changes proposed. For an unresolved conflict, preserve competing evidence in a separate Pending section and name the decision required. Do not mix pending material into the current facts.
5. For an accepted correction, remove the erroneous current claim and record that it was incorrect. For a legitimate change, record its effective date when known. Preserve future-effective changes alongside what applies today; do not prematurely replace current reality. If timing changes the next action and remains unclear, ask or keep it pending.
6. Reread the target, reconcile intervening edits, then update the concise current view and append the shared-contract entry to workspace/context/changes.md. Use source identity, target, and meaning to avoid duplicates. Update index entries only when needed and retain evidence links. Record last review and appropriate lifespan/review triggers without pretending a suggested cadence was agreed.
7. Inspect relevant indexed active work for assumptions or approvals affected by the accepted change. Mark those state files for rechecking, explaining why. Do not silently rewrite deliverables, rerun steps, or revoke unrelated approvals.
8. Check that current view, evidence, change history, and any affected state agree. If any write failed, state exactly what applied and what did not; retain pending work for recovery rather than reporting full success.

## Report

Summarize accepted changes, duplicate information left unchanged, pending decisions, and affected work requiring recheck. Link relevant files and disclose incomplete writes.
