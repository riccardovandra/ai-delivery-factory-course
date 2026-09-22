---
name: prime
description: Loads the context and saved progress needed for the current work. Use when starting a conversation or delivery process, or invoking '/prime'.
allowed-tools: Read, Grep, Glob
metadata:
  version: "1.0"
  threshold: 3
  creation-date: 2026-09-21
  last-revision-date: 2026-09-21
  build-doc: docs/build-doc.html
---

# Prime

## Purpose

Load the context and saved progress relevant to the current conversation or delivery process. Establish the correct unit and scope before work proceeds.

## Instructions

- Stay read-only. Do not create work, alter context, or execute delivery actions.
- Resolve the kit root from this skill's installed location.
- Prefer explicit user selection over inferred scope. Ask one question when multiple identities or active jobs fit.
- Load relevant current pages rather than every file or all source history.
- Treat pending claims as unresolved; do not use them as confirmed facts.

## Context Map

- `../../context-contract.md` (read): shared state, evidence, and retrieval contract.
- Kit-root `AGENTS.md` (read): operating instructions.
- Kit-root `context/index.md` and selected pages (read): scoped knowledge.
- Kit-root `workspace/index.md` and selected state file (read): active work and saved progress.
- Kit-root `workspace/setup/state.md` (read when setup is relevant): interrupted interview progress.

## Workflow

1. Read operating instructions and the shared contract. Read context and workspace indexes if present. If the blank kit has no context, report that plainly; do not invent defaults or automatically invoke setup.
2. Identify the requested outcome, unit, and client or internal scope from the user request and saved state. Use exact indexed identity. If more than one entry fits, ask which one before loading client-specific pages. A general conversation needs no invented client or active delivery.
3. Load general pages whose index conditions apply, then relevant unit and scope pages. Read the selected work state, or setup checkpoint when resuming setup. Consult evidence only when a question or conflict makes it necessary.
4. Check page status, effective dates, review triggers, and pending questions against the requested work. A passed review date signals uncertainty to check, not proof that a fact is false. Surface conflicts that affect the next action.
5. Identify the last completed output, pending human decision, blockers, and next saved action. Treat uncertain external-action outcomes as unresolved; do not recommend blindly repeating them.
6. Hand the selected context paths, scope, and next action back to the caller. Actual delivery execution remains subject to the user's request and the relevant process.

## Report

Briefly name the selected unit or conversation scope, the relevant saved position, and the next action. Mention material context gaps or conflicts. Do not claim unseen sources were checked.
