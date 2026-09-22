# Factory operating instructions

Keep durable context in `context/` and work products and process state in `workspace/`. Setup records the selected platform and its native configuration and skill directories in `workspace/setup/platform.json`. Follow the shared [context contract](.agents/context-contract.md).

All five starter skills are present in `.agents/skills/` from the start. `.claude` is a relative symlink to `.agents`, so both platforms use the same skills. Run setup only on explicit request. AGENTS.md is the sole project instruction file; never create CLAUDE.md.

## Starting and resuming

- Run the `prime` workflow at the start of a conversation or delivery process and whenever switching the active unit or client. Read its SKILL.md if the host cannot invoke it directly.
- Run `setup` only on explicit user invocation. Resume its checkpoint rather than repeating answered questions.
- Resolve the active work and its scope before loading client-specific context. Ask one focused question if identity is ambiguous.
- Load indexed relevant pages rather than all context and source history.

## Working

- Follow the user's agreed process and AI Matrix. Separate the potential mode from the mode used today.
- Keep assumptions and proposals distinct from confirmed facts. Surface conflicts relevant to the current task.
- Preserve the source and scope of durable information. Use `context-update` to reconcile it with what is already stored.
- Keep task progress, temporary ideas, and output drafts out of durable business context.
- Check inputs and handoffs. Save checkpoints after meaningful progress and before pausing for a decision.
- Record approvals against the specific artifact and version reviewed. Reconsider affected approvals when inputs or artifacts change.
- Keep external actions inside the user's authorization and available access. Setup or context capture does not itself authorize sending messages, publishing, or spending.
- Do not install dependencies or modify global settings as an incidental step. Report what access is needed.

## Closing

- Invoke `done` when the user ends the conversation or requests `/done`. Remind the user to use it before leaving if closure is not clear.
- Save completed work, output links, pending decisions, blockers, and the exact next action. Closing a conversation does not mean the unit is complete.
- Route durable changes through `context-update`. Persist unresolved proposals without silently promoting them to facts.
- Do not claim an automatic close hook exists. Save setup answers incrementally so interruption does not erase completed interview progress.

## Editing the kit

Use the bundled Meta Builder for delivery step skills and orchestration. Keep user-specific facts in context pages and pass them to skills through explicit inputs. Validate changed skills and report limitations without claiming unperformed live tests.
