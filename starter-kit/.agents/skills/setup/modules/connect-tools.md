# Connect the required tools

Turn the tools identified by process building into usable connections before any delivery skill is built, so Meta Builder writes skills against connections that actually work. A list of intended tools is not a completed connection. Assume a non-technical user: the agent does the lookup and bookkeeping; the user names tools, clicks connect, signs in, and restarts when told.

Page addresses below were current in September 2026. If one no longer resolves, find its current equivalent and tell the user the address changed.

1. Read the unit specification and the selected platform from `workspace/setup/platform.json`. List the tools each step needs. Ask only for missing selections, one focused question at a time: which service and account the user uses, which workspace or client it belongs to, and what the step needs to read or change. Do not infer client identity from an account's display name alone.
2. Check what already works. List the host's connected MCP servers and connectors (Claude Code: `/mcp`; Codex: `codex mcp list` or the app's MCP servers settings) and any existing CLI login a step can use. Reuse a connection that matches the intended scope and access.
3. Look up every remaining tool yourself; the user does nothing in this step.
   - Claude: check `claude.com/connectors/<tool>` or search the directory at `claude.com/connectors`.
   - ChatGPT/Codex: check the plugin directory at `chatgpt.com/plugins`.
   - Record whether an official connector or plugin exists on the selected platform, and the remote MCP server URL when the directory page shows one. A Claude directory page's server URL can also serve Codex users as a custom connection.
4. Show one checklist in the conversation, one line per tool, with its status and route:

   ```text
   Notion     ✅ official connector      → connect in your app
   Airtable   ⚠️ vendor MCP, not listed   → custom connector
   Fathom     ❌ nothing found            → build with Printing Press
   ```

5. Official route. Send the user to the platform page, tell them to search each listed tool, click Connect, and sign in:
   - Claude: `https://claude.ai/customize/connectors`. Connectors appear in Claude Code only when it is logged in with a claude.ai subscription, not an API key; check with `/status`. Some connectors, such as Gmail, Google Calendar, and Microsoft 365, must be connected on claude.ai. If a new connector does not appear, ask the user to restart the session and resume from saved state.
   - ChatGPT/Codex: `https://chatgpt.com/plugins`. Account-level plugins follow the user to ChatGPT and Codex. Tell the user to restart Codex after connecting.
6. Custom route, for tools without an official entry. Search the web for `<tool> MCP`, read the vendor's own page, and turn it into two or three plain steps. Prefer a remote server (an https URL) with browser sign-in.
   - Claude: Customize > Connectors > Add custom connector, paste the server URL, then Connect. On Team and Enterprise plans an owner adds it under Organization settings > Connectors first.
   - ChatGPT: turn on Developer mode (Settings > Security and login, or Settings > Connectors > Advanced), then Settings > Plugins > `+`, and paste the server URL. Custom connections need a paid plan.
   - A server that only runs locally (for example an `npx` command) cannot be a custom connector. Add it through the host CLI (`claude mcp add` or `codex mcp add`) only with the user's authorization to install it.
   - Prefer a vendor-published server; state plainly when a server is community-built or unverified.
7. Build route, when nothing exists. Offer Printing Press (`https://printingpress.dev`) and explain it plainly: you name the app or website, and it generates a small command-line tool, a Claude Code skill, and an MCP server for it; no API documentation is needed. First search its catalog of tools others have already built. Building a new one needs Go, Node, and Claude Code installed; Codex users still build in Claude Code. Every install runs code on the user's machine, so follow the user's dependency rule and get explicit authorization.
8. Keep credentials in the host's supported secret or authentication mechanism, such as the browser sign-in or the connector dialog. Do not ask the user to paste secrets into the conversation or write them into context, state, skill files, or the distributable kit. Record only safe connection references. Do not copy personal or global configuration into the starter kit or change unrelated accounts.
9. Verify each connection with the smallest appropriate read-only check, such as confirming the intended workspace and reading an authorized sample required by the step. Authentication alone does not prove the required capability works. Distinguish connected, verified for the tested capability, needs user action, and blocked. Verify write capability only with a separately authorized test; do not send messages, publish, or spend merely to finish setup.
10. Record each tool in `workspace/setup/tool-connections.md`: service, purpose, affected steps, required or optional, account or client scope, route (existing, official, custom, local, build), the connection name the skills will call, status, verification, and next action. Add concise tool usage and scope references to `context/general/tools.md` or a scoped page where tools differ by client. Add the route and connection name for each step to `workspace/setup/unit-spec.md` and the process map so Meta Builder builds skills against them. Mark affected required steps as needs checking when access is unavailable. An optional disconnected tool does not block unrelated work. If no external tool is required, record that instead of manufacturing a connection task.
11. Show the updated checklist and save the next exact action in setup state. Resume pending connections from their recorded status rather than restarting sign-in or reconfiguring working integrations.

Completion: every required tool is verified for the capability needed for first use, or its affected workflow is explicitly marked blocked with its next action. State what was tested and what remains untested. Never report the factory ready merely because configuration files exist.
