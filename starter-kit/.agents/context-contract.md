# Shared context and state contract

This contract connects setup, prime, done, context-update, and Meta Builder. Paths are relative to the starter-kit root. Resolve the root from the installed skill location, never from a guessed current directory.

## Context map

`context/index.md` maps current knowledge. Each entry records path, scope, purpose, when to load it, and status. Use explicit client or internal scope identities; never select a client using only a similar name. Start with `context/general/` and `context/unit/`. Mirror the skeleton recorded in `workspace/setup/architecture.json` for scoped facts, so client, campaign, or track knowledge has a defined home instead of collecting in `general/`. Create a scope subtree when its first real work exists, not in advance.

Each current page records its scope and status, concise current facts, supporting evidence, last-reviewed date, suggested lifespan and review trigger, and relevant pending questions. Choose stable, semi-stable, or volatile based on the actual information, not a fixed universal calendar. Ask about change triggers; mark a suggested cadence as proposed if not agreed. Review dates indicate a check is due, not that content is false.

Keep current facts readable rather than wrapping every sentence in metadata. Distinguish dated facts or paragraphs when different effective dates matter. Label uncertainty explicitly. Never blend pending claims into current facts.

## Evidence and reconciliation

Use provided documents, exact relevant excerpts, or a dated interview answer as evidence. Record where it came from; do not invent a transcript path, URL, approval, or effective date. Save supplied source material under `workspace/sources/` when preservation is needed and authorized. Copy rather than move the original. Do not bulk-copy unrelated private material.

Before applying a candidate fact, compare it with the relevant current pages. Distinguish duplicate, addition, correction of an error, dated change to a formerly true fact, and unresolved conflict. Apply explicit unambiguous user instructions and changes already authorized. Other inferred changes remain proposals. A newer statement alone does not settle authority, scope, or ambiguity.

For accepted changes, update the current view and append a concise entry to `workspace/context/changes.md` with date, scope, target page, old and new meaning, correction versus dated change, evidence, and authorization. Create this history file on first use; do not load it by default. Preserve a future-effective change without prematurely replacing what applies today. Old statements corrected as errors must not be presented as formerly valid facts.

Store unresolved changes in a clearly marked Pending section on the relevant context page, with competing evidence and the question needed to resolve them. If there is no safe target page or scope yet, use `workspace/context/pending.md` and link it from `context/index.md` as pending, never current knowledge. Do not invent a client identity to file a change.

Use source identity, target, and meaning to avoid duplicate changes on repeated `/done`. Read the page again before writing. If someone else changed it, reconcile the current version; do not overwrite unrelated edits. Preserve accepted information when compacting pages. If a write fails, report it and retain the pending work; do not report success.

For accepted changes, inspect the indexed active work and identify relevant assumptions or approvals affected by the change. Mark them for rechecking in their state files; do not silently execute or rewrite delivery outputs. The system cannot detect business changes that have not been supplied or observed.

## Setup state

`workspace/setup/state.md` records:

- Status: not started, in progress, blocked, or ready for first use.
- Current module and next question or action.
- Answers already collected, with unknowns clearly marked.
- Completed modules and links to produced files.
- Confirmed decisions and separate proposed choices.
- Missing information, access, and unresolved questions.
- Last saved date.

Track completion separately for platform selection/verification, agent instructions, context building, process building and preview, tool connection, workspace architecture, delivery skill creation, and readiness checks. `AGENTS.md` records workspace purpose, how to work with the user, and how to communicate with the user alongside the kit's operating rules. Do not create CLAUDE.md.

`workspace/setup/platform.json` records the selected platform, its native config and skill directories, AGENTS.md as the instruction file, and whether automatic instruction loading was verified with evidence. Reuse the saved selection. All starter skills ship in `.agents/skills/` and `.claude` links to `.agents`; choosing a platform never moves or copies them. File presence does not certify host behavior. Resolve generated skill and configuration paths from this record. General business context and delivery state stay in context/ and workspace/ on either platform.

`workspace/setup/tool-connections.md` records required and optional services, intended account/scope, affected steps, connection method, status, capability-check evidence, limitations, and next actions. It contains no secrets. A configured or authenticated service is not automatically verified for the capability a step needs. Save pending sign-in and permission actions so tool setup can resume.

Setup saves after each meaningful answer and file-producing step. Answering introductory questions does not mark all setup complete.

`workspace/setup/architecture.json` records the chosen workspace skeleton, container and work levels, path shape, and naming convention, using setup's `modules/workspace-architecture.md` schema. Skills that create delivery work derive the folder path and name from this record instead of asking the user to approve a slug per job. `confirmed` false means the skeleton is still proposed.

`workspace/setup/unit-spec.md` is the handoff to Meta Builder. It links the durable unit definition, process, AI Matrix, standards, and context paths under `context/unit/`. It records selected steps to build, agreed inputs and outputs, dependencies, human decisions, tool availability, and outstanding checks. It is a build brief, not a competing permanent copy of business facts.

`workspace/setup/process-map.json` describes the process blocks and skill assignments using setup's `modules/process-preview.md` schema. `workspace/setup/process-map.html` is its generated visual view. Keep this map consistent with the unit specification and refresh actual file paths and observed validation status after builds. An unresolved Matrix assignment stays visibly needs checking. The map does not execute work or grant approvals.

## Delivery state

`workspace/index.md` is a short list of active work, with unit identity, the grouping identity named by the chosen skeleton, state path, and status. Its path shape and columns follow `workspace/setup/architecture.json`. Before writing outputs, the orchestrator or independently invoked step selects or resumes the intended indexed work, or derives a work folder path from the recorded skeleton and naming convention and adds its entry when the user has authorized a new task. Ask only when the intended work or scope identity is ambiguous. Prime does not perform this creation. Do not populate fictitious work in the blank kit.

Use `state.md` inside each work folder, at the path the recorded skeleton defines, for each actual delivery. Record the relevant context paths, current step, completed outputs, pending questions, blockers, next action, and approvals tied to an artifact path and identifiable revision. Record evidence of external actions before considering them complete; do not repeat an action with uncertain outcome on resume.

`prime` reads state but does not create or change work. If multiple active entries fit and the request does not select one, ask. `done` updates the active state. If a general conversation has no selected work, save its checkpoint under `workspace/sessions/<session-id>.md` and index it only as a conversation, not a delivery unit.

## Readiness

Distinguish draft written, structural checks passed, behavior checked in a local example, and live operation tested. Generated files alone prove only that a draft exists. Unavailable required tools or unresolved critical inputs keep affected steps marked needs checking. Preserve the course distinction between a V1 ready for first use and a proven production process.
