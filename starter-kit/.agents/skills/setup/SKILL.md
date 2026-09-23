---
name: setup
description: Guides the starter kit from first interview to a configured delivery unit. Use when the user invokes '/setup'.
disable-model-invocation: true
metadata:
  version: "1.5"
  threshold: 3
  creation-date: 2026-09-21
  last-revision-date: 2026-09-23
  build-doc: docs/build-doc.html
---

# Setup

## Purpose

Guide the user through configuring the starter kit for their business and one recurring unit of delivery. Build their root agent instructions, organize context, create delivery skills, and connect required tools, preserving progress throughout.

## Instructions

- Run only on explicit user invocation. Do not restart setup when the user asks a general question.
- Ask one focused question per turn. Reuse answers already supplied and accept unknown answers without inventing facts.
- Save after each meaningful answer and each produced artifact. Do not wait until the interview ends.
- Keep confirmed decisions separate from proposals. Follow ordinary user authorization without adding a universal confirmation gate.
- Treat documents as optional support. Never require an existing documented process.
- Keep generated files and project configuration inside this kit. Connect only tools needed for the selected process; do not modify unrelated workspaces or install dependencies without the user's authorization.

## Context Map

- `../../context-contract.md` (read): shared paths, context, evidence, progress, and readiness rules.
- `modules/platform-check.md` (read): confirm the initial platform choice and AGENTS.md compatibility.
- `modules/agent-instructions.md` (read): build AGENTS.md using the three-part operating framework.
- `modules/context-building.md` (read): general and specialized context interview.
- `modules/process-building.md` (read): unit definition and delivery-skill handoff.
- `modules/process-preview.md` (read): structured process map and HTML preview contract.
- `modules/connect-tools.md` (read): find, connect, and verify the tools the unit's steps need, before skills are built.
- `modules/workspace-architecture.md` (read): delivery structure menu, naming convention, and index schema.
- `scripts/render_process.py` (execute with explicit input/output paths): validate and render the map without dependencies.
- Kit-root `workspace/setup/state.md` (read+write): answers, module, decisions, and next question.
- Kit-root `context/index.md` and relevant indexed pages (read+write): durable context.
- Kit-root `workspace/setup/architecture.json` (read+write): chosen workspace skeleton, path shape, and naming convention.
- Kit-root `workspace/setup/unit-spec.md` (read+write): Meta Builder handoff.
- Kit-root `workspace/setup/tool-connections.md` (read+write): connection status, capability checks, and pending user actions; no secrets.
- `../meta-builder/SKILL.md` (read when building): bundled primitive-building workflow.
- `../context-update/SKILL.md` (read when correcting existing context): authorized changes and evidence reconciliation.

## Workflow

1. Resolve the kit root from this installed skill path. Read root `AGENTS.md`, the shared contract, saved platform selection, and any setup state. Run `modules/platform-check.md` first; if selection is missing, ask which platform the user uses and record it as described in that module. Reuse a recorded platform choice and verification evidence instead of reasking. Then resume the next unanswered interview question.
2. On first use, explain briefly: setup builds the agent instructions, creates context, defines the unit, connects its tools, and builds its delivery skills. Initialize setup state with status `in progress`, the current module, and next question.
3. Collect the user's name, business name, website if available, and team size, one at a time. Skip questions already answered. A supplied website does not mean its contents were read; if consulted, record source and distinguish website claims from confirmed facts.
4. Run `modules/agent-instructions.md` to build the user's AGENTS.md. Preserve the kit's operating rules and save the completed instruction choices. Do not create CLAUDE.md.
5. Run `modules/context-building.md`. Save after every meaningful answer. If the selected unit is still unclear, gather general context first and return for specialized context once the unit is identified.
6. Run `modules/process-building.md`. Return to context-building only for specific gaps that prevent the defined unit from working. Avoid repeating broad interviews.
7. Run `modules/connect-tools.md` to find, connect, and verify the tools the unit's steps need, and record each step's route and connection name in `workspace/setup/unit-spec.md`. Resume outstanding sign-in or permission actions from saved state. Record precise blockers; continue independent setup work.
8. Run `modules/workspace-architecture.md`. Use the defined unit to rank the skeleton menu, confirm the naming convention, create the container level, save `workspace/setup/architecture.json`, and add the path shape to `workspace/setup/unit-spec.md`. Do not hand off to Meta Builder with the structure still proposed.
9. Read bundled Meta Builder and give it `workspace/setup/unit-spec.md` and the process map. Within the user's authorized setup, have its subagents build the assigned independent step skills and their orchestrator against the recorded connections. Refresh the map's implementation files and render the preview after building. Build steps whose tools are still blocked with that blocker visible rather than stopping all setup.
10. Check that root instructions and context paths match the configured unit, human decisions are defined, generated skills pass their checks, and required tool capabilities have verification evidence. Walk one representative unit through the handoffs using a local example. Record what was checked and what still requires live operation; do not execute external actions merely to finish setup. Refresh the process preview after connection changes.
11. Save actual readiness and the next action. Use `ready for first use` only when native instruction loading, required inputs, tools, and local behavior checks support it. Missing critical information keeps the affected work blocked or in progress.

## Report

Report the agent instructions, context, delivery skills, and tool connections produced, with links and the next usable action. State incomplete checks or missing access plainly. During the interview, ask only the next focused question.
