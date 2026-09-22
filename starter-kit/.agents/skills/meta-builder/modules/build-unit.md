# Build a unit

Read the build handoff's links to the unit definition, process, AI Matrix, and standards. For each selected step identify its inputs, required context, output artifact, acceptance criteria, dependencies, tool availability, execution ownership, and decision ownership. An explicit user instruction is authorization within its stated scope; do not add a second approval gate for drafting.

Name step skills `<unit>-<step>` and the orchestrator `run-<unit>`. Use lowercase letters, numbers, and hyphens. Check existing paths before creating them. Keep skill files under `.agents/skills/`. Replace every `{{placeholder}}` before validation.

Each step must check inputs before acting, invoke prime or follow its instructions, produce its declared output, verify acceptance criteria, and return a handoff. When used independently, it must also save progress through done at conversation close. Orchestration reads the skill for each step, verifies the prior output, and never treats a filename's existence as evidence that acceptance criteria passed.

Before an independent step writes outputs, it must select or resume the intended indexed work, or create and index a scoped work folder for an authorized new task. Ask only when the work or scope identity is ambiguous. Prime remains read-only; the executing step owns this work creation. Include new independent work creation and existing work resumption in the independent-invocation check.

The orchestrator creates an authorized work entry in `workspace/index.md` and stores progress at `workspace/<work-id>/state.md`. Record selected scope, context paths, current step, accepted outputs, decisions, blockers, and next action. Tie approvals to an identifiable artifact revision. Recheck changed inputs before resuming. Do not repeat an external action with an uncertain outcome; reconcile its outcome first. Pause affected work at human decision points while preserving useful independent progress.

Write a JSON manifest with this exact shape (the values below are schema descriptions, not example business data):

```json
{
  "unit": "unit-slug",
  "requirements": ["workspace/setup/unit-spec.md"],
  "skills": [
    {
      "name": "unit-step",
      "path": ".agents/skills/unit-step/SKILL.md",
      "kind": "step",
      "inputs": ["Nonempty input contract"],
      "outputs": ["Nonempty output contract"],
      "references": ["context/index.md"],
      "depends_on": []
    },
    {
      "name": "run-unit",
      "path": ".agents/skills/run-unit/SKILL.md",
      "kind": "orchestrator",
      "inputs": ["Nonempty run input contract"],
      "outputs": ["Nonempty unit output contract"],
      "references": ["context/index.md"],
      "depends_on": ["unit-step"]
    }
  ]
}
```

List steps in dependency order and the orchestrator last. Include all durable requirements and local references needed by the generated skills. Paths must exist within the kit. Inputs and outputs are descriptions, not files that must already exist before first use.

After structural checks, use supplied fixtures or clearly labeled synthetic fixtures kept only in the build directory. Check a step independently, a missing input, a required human decision if one exists, and an interrupted orchestration resume. Record expected versus observed outcomes. If a runtime is unavailable, perform a documented instruction walkthrough and mark runtime execution untested. Never count a walkthrough as a live test. If no human decision exists, record that case as not applicable with the reason.

For each generated skill, also write `docs/BUILD-DOC.md` describing its inputs, outputs, invocation, decisions, checks, and limitations. Use the bundled standard-library renderer at `scripts/render_build_doc.py` if available to produce `docs/build-doc.html`; add `build-doc: docs/build-doc.html` to metadata only after that output exists. If the renderer is unavailable, retain the Markdown guide and report that HTML was not generated.

## Build the process skill list with subagents

Read the selected skill list from `workspace/setup/unit-spec.md`. If setup has created `workspace/setup/process-map.json`, read its schema in `.agents/skills/setup/modules/process-preview.md`; do not introduce a second schema. Match generated names and paths to that map. Preserve each block's inputs, actions, outputs, checks, files, current AI Matrix mode, and expected user response. Assist and Gate steps must state what the user receives and exactly which decision or response is needed. Do not substitute a proposed future mode for the agreed current mode.

When subagent tools are available, assign one bounded worker per independent step skill. Limit simultaneous workers to available slots and queue additional steps. Give each worker the selected requirements, shared contract, template, relevant map block, and exclusive ownership of its skill directory. Tell every worker: you are not alone in the workspace; do not revert other edits; adapt to shared changes. Workers must not edit the shared process map, registry, manifest, or other skills. Require a report of files, input/output contracts, unresolved requirements, and checks actually performed.

The coordinator reconciles returned contracts, verifies dependencies and human decision boundaries, and then builds the orchestration skill. A separate read-only validator agent checks structural results and fixture behavior against the process map and unit requirements; the coordinator resolves defects within the authorized build. If subagent tools are unavailable, build sequentially and disclose that no subagents were used. If separate validation is unavailable, disclose same-context checking rather than claiming independent review.

After building, update only generated file references and actual validation status in the existing process map, following its schema. If build findings require a process decision to change, mark it unresolved instead of silently changing the agreed process. Follow setup's process-preview module to refresh the visual artifact, or return the exact changes to the active setup coordinator so it performs the refresh once. Record and report whether the preview was refreshed; do not claim it if the operation failed.
