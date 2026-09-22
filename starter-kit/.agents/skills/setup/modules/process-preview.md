# Process preview

Produce an inspectable process map alongside the unit specification. Read the durable process definition rather than inventing a business example. Save `workspace/setup/process-map.json`, then run the bundled renderer with explicit paths:

```text
python3 <setup-skill>/scripts/render_process.py <kit-root>/workspace/setup/process-map.json <kit-root>/workspace/setup/process-map.html
```

Use this JSON shape. Every field is required except `validation_status`, which defaults to `Draft; not behavior-tested`. Text fields must be nonempty, except arrays explicitly allowed to be empty. Use descriptive `needs checking: ...` text for unresolved content; never fabricate a completed check or implementation.

```json
{
  "title": "Confirmed unit name",
  "steps": [
    {
      "id": "step-id",
      "title": "Step title",
      "skill": "planned-skill-name",
      "current_mode": "Assist",
      "potential_mode": "Delegate",
      "validation_status": "Draft; not behavior-tested",
      "depends_on": [],
      "inputs": ["Required input and source"],
      "actions": ["Internal action"],
      "outputs": ["Produced artifact and receiving step"],
      "checks": [
        {"criterion": "Observable validity condition", "pass": "Proceed with accepted output", "fail": "Pause and repair or ask a specific question"}
      ],
      "implementation_files": [],
      "user_response": "What the user sees",
      "human_decision": "What the user must decide"
    }
  ]
}
```

Modes are exactly `Automate`, `Gate`, `Assist`, `Delegate`, or `Needs checking`. Use `Needs checking` when an assignment is unresolved rather than fabricating a matrix choice; it remains visibly unresolved in the preview. Each step requires at least one input, action, output, and check. Dependencies reference step IDs, never skill names. An empty dependency array is valid for entry steps. `implementation_files` lists planned or actual file/code paths and must be nonempty for current Automate or Gate operations; identify planned files in their text and do not imply they exist. It may be empty otherwise. `user_response` and `human_decision` are required strings for every step; for Assist/Gate they must describe the actual response and decision. For modes without a human decision, use `No routine human decision` and describe the outcome report. For unresolved modes, mark these fields as needing checking.

Create one skill build assignment per independent step with ownership, input/output contracts, and this map entry, plus an orchestrator assignment. Include those assignments in the unit specification for Meta Builder's subagents. The preview does not execute operations or build skills.

Render after the process is defined, offer the HTML artifact for inspection, and refresh it after skills are built so planned versus actual files are accurate. Update each step's optional `validation_status` only with actual observed check outcomes and their limits; do not substitute a success badge for unperformed behavioral tests. Keep unresolved choices visibly marked. Renderer success checks structure only; it does not establish business correctness, file existence, or live operation readiness.
