# AI Delivery Factory starter kit

All five skills are included and ready to read. Open this folder in Claude Code or Codex and invoke setup, or send:

> Read .agents/skills/setup/SKILL.md and begin setup.

Setup first asks which platform you use, then builds your AGENTS.md instructions, general and specialized context, your workspace structure, unit delivery skills, process preview, and required tool connections. It saves answers incrementally.

```text
starter-kit/
  AGENTS.md
  START-HERE.md
  .agents/
    context-contract.md
    meta-builder/registry.json
    skills/
      setup/
      prime/
      done/
      context-update/
      meta-builder/
  .claude -> .agents
  context/
  workspace/
```

`.agents/skills/` is the single source for all skills. `.claude` is a relative directory symlink to `.agents`, so Claude sees the same files at `.claude/skills/`. Edits through either path affect the same file. Setup never installs a second skill copy.

Claude configuration, when needed, is addressed as `.claude/settings.json` and physically lives in `.agents/settings.json` through the link. Codex configuration is created in `.codex/config.toml` only when needed. The shared context contract and skill registry remain in `.agents/` for both platforms.

Use `/setup`, `/prime`, and `/done` in Claude, or the corresponding explicit skills in Codex. If discovery needs a project refresh, read the skill file directly. AGENTS.md remains the only project instruction file. Setup verifies host loading before claiming readiness; the kit creates no CLAUDE.md.

Preserve the symlink when extracting or copying this kit. If an archive tool turns it into a plain file, restore `.claude -> .agents` before using Claude. Do not overwrite an existing real .claude directory.

Closing the app does not automatically run done. No accounts or dependencies are preinstalled. Tool connections and representative workflow checks happen during setup.
