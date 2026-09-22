# Check the selected platform

Read `workspace/setup/platform.json` before other interview modules. If absent, ask whether the user uses Claude Code or Codex, then save the selection with `platform` (`claude` or `codex`), `config_dir` (`.claude` or `.codex`), `skills_dir` (`.agents/skills`), `instruction_file` (`AGENTS.md`), and `instructions_verified: false`. Create workspace/setup/ if needed. Preserve saved answers and verification evidence. Do not guess from the tool running the interview.

## Paths and invocation

| Platform | Project configuration | Skills | Future explicit invocation |
| --- | --- | --- | --- |
| Claude Code | `.claude/settings.json` | `.agents/skills/` | `/setup` |
| Codex | `.codex/config.toml` | `.agents/skills/` | `$setup` or the host's skill picker |

Use the saved `config_dir` and `skills_dir` for subsequent setup and builds. Root `AGENTS.md` is the sole project instruction file the kit creates. Never create CLAUDE.md or an import adapter.

Claude Code's shared project MCP definitions belong in root `.mcp.json`; personal overrides use `.claude/settings.local.json`. Codex project MCP definitions belong in `.codex/config.toml`. Create connection entries only when actual tools require them. Do not distribute local overrides or credentials.

## Verify instruction loading

For Codex, open the kit as the project and verify its AGENTS.md guidance is loaded. Project configuration also requires the project's trust flow. Do not alter approval policy or global settings to bypass it.

For Claude Code, native AGENTS.md support requires version 2.1.277 or later and compatible session settings. Ancestor Claude instruction files, unavailable feature flags, disabled built-in support/hooks, or the first session after an upgrade can affect loading. Check the startup loaded notice or the host's reported instruction sources. Reading the file manually in this conversation does not prove automatic loading next time. Follow the [official troubleshooting guide](https://code.claude.com/docs/en/memory#agentsmd) for the actual environment; do not inject unsupported project settings or delete other instruction files.

Record `instructions_verified` and concrete evidence in platform.json only after checking. If native loading is unavailable, preserve an explicit compatibility blocker and the next corrective action. Continue independent interview work by reading AGENTS.md explicitly, but do not mark unattended resumption or factory readiness verified. Offer a supported host/version/session correction; do not silently add CLAUDE.md or hooks.

All skills already exist in `.agents/skills/`; `.claude` must remain a relative symlink to `.agents`. Do not copy or reinstall skills on platform selection. Create host configuration only when needed, preserving existing settings. Skill discovery and instruction loading must be checked in the selected host. Record unavailable checks honestly.
