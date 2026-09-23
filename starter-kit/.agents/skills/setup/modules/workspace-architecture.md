# Workspace architecture

Decide how delivery work is organized once the unit is defined, so the structure fits the work rather than the reverse. Offer a menu of known skeletons rather than asking the user to invent a structure. The work folder's own internals are set by process building; this module decides only what sits above the work folder, and mirrors that same axis into `context/`.

Run this module after process building and tool connection, and before the Meta Builder handoff. The unit, its steps, and who it is delivered for are known by then, and no skill has yet committed to a path.

## 1. Read the shape already captured

Read `context/general/business-profile.md`, saved setup answers, the unit pages under `context/unit/`, and `workspace/setup/unit-spec.md`. From the unit's start trigger, recipient, and outputs, identify whether delivery is grouped by named external clients, by named pushes producing repeated outputs, by internal ongoing tracks, or by nothing above the individual job. Use this to rank the menu, not to skip it. Present the ranked menu and let the user choose.

## 2. Present the skeleton menu

Offer these four with their trade-offs in one turn. Show the path shape, not prose alone.

**A. Client and project**

```text
workspace/clients/<client>/<project>/<work-id>/
context/clients/<client>/
```

Use when work is bought by named external clients and one client returns for distinct engagements. Grouping identity is the client. Choose this when "what is in flight for this client" is a question the user asks.

**B. Campaign and deliverable**

```text
workspace/campaigns/<campaign>/<deliverable>/
context/campaigns/<campaign>/
```

Use when one named push produces many comparable outputs such as ads, variants, or creatives. Grouping identity is the campaign. Choose this when outputs are counted and compared inside a push.

**C. Internal track**

```text
workspace/tracks/<track>/<work-id>/
context/tracks/<track>/
```

Use when there is no external buyer and work runs as ongoing internal streams such as a content pipeline or an operations area. Grouping identity is the track.

**D. Flat**

```text
workspace/<work-id>/
```

Use when volume is low and single-stream, and no grouping level earns its cost. State plainly that this is the weakest option for answering portfolio questions, and that moving to A, B, or C later means relocating existing work folders.

If none fit, let the user name their own two levels. Record it as custom with the same fields the menu options carry. Do not exceed two levels above the work folder at setup time; deeper nesting is added later only against an actual need.

## 3. Confirm the naming convention

Settle slug rules once so later work is never renamed by negotiation. Record the pattern, the separator, and the casing. Default to lowercase hyphenated slugs derived from the grouping identity plus the unit, for example `sf-media/ai-content-workflow`. Confirm the convention with the user and save it. After this, a new work folder's name is derived, not proposed as an open question. Ask only when the grouping identity itself is ambiguous.

## 4. Materialize the skeleton

Create the chosen container directory and its `context/` mirror. Do not create speculative client, campaign, or track folders for parties that do not exist yet. Create a grouping folder when its first real work is authorized. Creating the empty container level at setup is correct; populating it with invented names is not.

## 5. Record the decision

Write `workspace/setup/architecture.json`:

```json
{
  "skeleton": "client-project",
  "container_level": "clients",
  "container_label": "client",
  "group_level": "project",
  "work_level": "work-id",
  "workspace_path": "workspace/clients/<client>/<project>/<work-id>/",
  "context_path": "context/clients/<client>/",
  "naming_convention": "lowercase hyphenated slug",
  "confirmed": true
}
```

Use `"skeleton"` values `client-project`, `campaign-deliverable`, `internal-track`, `flat`, or `custom`. `confirmed` is false while the choice is still proposed. Every skill that creates work resolves its path from this record rather than asking the user again.

## 6. Update the indexes and instructions

Extend `workspace/index.md` to carry the grouping identity as its own column, so the table answers what is in flight and for whom. Note the chosen path shape above the table. Extend `context/index.md` with the mirrored scope so client, campaign, or track facts have a defined home instead of collecting in `general/`. Record the skeleton, path shape, and naming convention in the user's `AGENTS.md` so the convention is loaded on every session rather than rediscovered.

## 7. Save state

Record the chosen skeleton, the confirmed naming convention, the created paths, and the next action in `workspace/setup/state.md`. Track this module's completion separately from context building and process building. Add the path shape and naming convention to `workspace/setup/unit-spec.md` so the skills Meta Builder generates derive their work paths from `architecture.json` instead of inventing a location.
