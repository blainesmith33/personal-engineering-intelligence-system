# PEIS Planning Environment v1

## 1. Authority and role split

This environment has four layers with strict authority boundaries.

**PEIS**

Authoritative execution system. Sole authority for schemas, capability legality, validation outcome, execution, and persisted artifacts.

**qwen2.5:3b**

Grounded draft generator only. Produces a structured candidate plan draft inside a constrained action surface. Never trusted directly.

**Deterministic validator/rewriter**

Structural gate. Enforces schema, allowed actions, required fields, and repair rules. This is the first hard boundary between model output and PEIS.

**ChatGPT**

Second-pass adjudicating planner. Invoked only when deterministic repair cannot produce a valid plan or when ambiguity/failure/halt conditions are detected.

That preserves the stated architecture: qwen drafts, validator gates, ChatGPT adjudicates, PEIS remains authority.

## 2. Session snapshot contract

Each planning session should begin by materializing a **PlanningSessionSnapshot**. This is the deterministic planning envelope.

It should bind:

- `capability_inventory_snapshot_id`
- `policy_snapshot_id`
- `grounding_corpus_version`
- `model_id`
- `model_hash` if available
- `prompt_pack_version`
- `plan_schema_version`
- `action_schema_version`
- `curated_examples_set_id`
- optional `relevant_execution_examples_set_id`

This snapshot is loaded once at startup and held fixed for the session.

**Required invariant:** No plan generation should occur without an explicit session snapshot. Every emitted candidate plan and validated plan should reference that snapshot or its component IDs.

## 3. Grounding stack precedence

The locked precedence is:

1. schema-constrained generation layer
2. strict prompt pack / role contract
3. retrieval context

### Layer 1 — schema-constrained generation

This dominates everything else and provides:

- the only allowed top-level fields
- the only allowed action types
- allowed step shapes
- required/optional field rules
- step ordering constraints if any
- enum restrictions
- forbidden fields
- canonical serialization expectations

This should be injected as a machine-readable action surface, not prose only.

### Layer 2 — strict prompt pack / role contract

The prompt pack should define:

- qwen is a PEIS draft planner
- qwen may only use capabilities present in the current snapshot
- qwen must not invent domains, capabilities, or fields
- qwen must output only structured draft content
- qwen must prefer omission over invention
- qwen must explicitly mark unresolved ambiguity rather than hallucinate

### Layer 3 — retrieval context

Allowed retrieval sources:

- capability inventory snapshot
- current policy snapshot summary
- plan schema summary
- curated valid PlanRecord examples
- relevant successful prior plans only when explicitly relevant
- curated failure/correction examples

Do not dump broad execution history into context.

## 4. Persistent environment structure

The proposed dedicated environment directory:

```text
peis_planning_env/
├── snapshots/
│   ├── capability_inventory/
│   ├── policy/
│   ├── grounding/
│   ├── prompt_packs/
│   └── session/
├── corpus/
│   ├── canonical/
│   │   ├── schemas/
│   │   ├── capability_inventory/
│   │   ├── policy/
│   │   └── prompt_pack/
│   ├── examples/
│   │   ├── valid_plans/
│   │   ├── failure_cases/
│   │   └── correction_cases/
│   └── retrieval_index/
├── runtime/
│   ├── requests/
│   ├── drafts/
│   ├── repaired/
│   ├── escalations/
│   └── validated/
└── logs/
```

### What persists across sessions

Persist exactly:

- capability inventory snapshots
- prompt pack / role contract versions
- grounding corpus versions
- prior validated plans
- failure cases and correction examples

Persisted failure/correction examples are instructional, not authoritative. Schemas, policy, and capability inventory remain authoritative.

## 5. Planning pipeline

### Phase A — startup binding

At startup:

1. load current capability inventory
2. load current policy snapshot
3. load current prompt pack version
4. load current schema versions
5. build or load grounding corpus version
6. produce `PlanningSessionSnapshot`
7. expose only that bound snapshot to the session

No planning should happen before this completes.

### Phase B — request normalization

Normalize the human objective into a stable internal planning input, separating raw conversational phrasing from planning input. Example:

```json
{
  "planning_request_id": "…",
  "objective": "Run the PEIS test suite",
  "constraints": [
    "use known capabilities only",
    "emit PEIS-valid structured draft only"
  ],
  "session_snapshot_id": "…"
}
```

### Phase C — qwen draft generation

qwen receives only:

- role contract
- allowed output shape
- capability inventory snapshot
- policy snapshot summary
- minimal relevant examples
- normalized planning request

qwen outputs a candidate structured draft, not a freeform answer. Example output surface:

```json
{
  "objective": "…",
  "steps": [
    {
      "step_id": "01",
      "action_type": "run_pytest",
      "description": "Run pytest with minimal verbosity"
    }
  ]
}
```

The exact shape should mirror the locked PEIS planning surface.

### Phase D — deterministic validation and repair

The validator/rewriter applies fixed repair passes in ordered sequence.

1. **Structure normalization**
   - missing top-level containers
   - field ordering
   - canonical key names
   - trimming commentary outside JSON

2. **Schema repair**
   - remove forbidden fields
   - coerce simple type mismatches if allowed
   - fill deterministic defaults if policy permits

3. **Capability legality repair**
   - reject unknown `action_type`
   - reject capability aliases
   - reject domain inventions
   - reject actions not present in current capability snapshot

4. **Plan hygiene repair**
   - renumber step IDs if deterministic rules allow
   - remove duplicate no-op garbage
   - reject semantically empty steps

5. **Policy gate**
   - reject disallowed actions
   - reject unsafe or policy-conflicting plans

Validator result categories:

- `VALID`
- `REPAIRED_VALID`
- `ESCALATE_CHATGPT`
- `HARD_FAIL`

No silent freeform fallback.

## 6. ChatGPT escalation contract

ChatGPT should not be in the hot path unless needed.

Escalate only when:

- deterministic repair failed
- ambiguity blocks safe plan formation
- capability misuse indicates semantic confusion
- the request implicates a halt or governance-sensitive condition
- multiple valid interpretations exist and deterministic repair cannot choose

The escalation input bundle contains:

- original normalized request
- qwen draft
- validator failure report
- capability inventory snapshot
- policy snapshot summary
- prompt pack version
- minimal relevant examples

ChatGPT's task is to diagnose why the draft failed, repair it into a PEIS-valid candidate plan, preserve user intent, use only available capabilities, and return only a compliant plan payload. If ChatGPT still cannot produce a valid plan, hard-fail.

## 7. Capability inventory handling

Because startup refresh was selected, capability discovery is a startup-time build artifact.

At startup:
- enumerate registered capabilities
- build canonical manifest
- assign snapshot ID
- expose only that manifest for the full session

During the session:
- do not mutate visible capability surface
- do not re-query registry for each prompt
- if runtime detects inventory drift, mark session stale and require a new startup snapshot

## 8. Prompt pack design

Use a versioned prompt pack, not ad hoc instructions.

Suggested pack structure:

```text
prompt_pack_v1/
├── system_role.txt
├── capability_usage_rules.txt
├── domain_invention_prohibition.txt
├── output_contract.txt
├── ambiguity_policy.txt
└── examples_manifest.json
```

System role content should include:
- you are a PEIS draft planner
- you may only use actions from current capability inventory
- do not invent actions, fields, or execution domains
- output only structured candidate plan
- if uncertain, express uncertainty within allowed schema or omit unsupported steps
- never explain outside the payload unless specifically requested by the environment

The prompt pack should not be the only defense. It is supportive, not authoritative.

## 9. Retrieval corpus design

Retrieval should be small, curated, and typed.

Corpus partitions:

1. **authoritative canonical**
   - plan schema
   - action schema
   - capability inventory snapshot
   - current policy snapshot
   - prompt pack metadata

2. **instructional examples**
   - validated plans
   - correction examples
   - failure examples

3. **session-relevant examples**
   - small subset of recent successful plans relevant to request class

Prefer exact-match / type-based retrieval over semantic sprawl. For example, a test request should retrieve valid examples containing `run_pytest`; file operations should retrieve only examples tied to those capabilities. Do not dump broad execution history into context.

## 10. Domain-invention prevention by architecture

The system should make invention nearly impossible.

Required controls:

- Allowed `action_type` must come from current capability snapshot enum
- Output parser should reject unknown step keys
- Unknown domains/capabilities must fail validation immediately
- Retrieval should only expose PEIS-internal action vocabulary
- Prompt pack should explicitly forbid aliases unless canonical alias mapping exists
- Rewriter must not map invented actions by “best guess” unless an explicit deterministic alias map exists

Use a finite action-selection representation in the draft surface wherever possible. Expose current allowed actions in a bounded list for the session and require selection from that set.

## 11. Learning substrate without authority leakage

Authoritative:
- schemas
- capability snapshots
- policy snapshots
- validated artifact contracts

Instructional but non-authoritative:
- prior validated plans
- failure examples
- correction examples
- ChatGPT repair cases

A successful repair can become a future example, but it does not change legality. Only authoritative artifacts define legality.

## 12. Deterministic target definition

Because local model drafts may vary, determinism should attach to the validated plan envelope, not the raw token stream.

Given the same:
- normalized planning request
- capability inventory snapshot
- policy snapshot
- grounding corpus version
- model version
- prompt pack version
- schema versions

the system should aim to produce the same validated plan envelope.

If qwen emits two slightly different drafts that normalize to the same repaired valid plan, that is acceptable. The validator/rewriter layer must canonicalize aggressively.

## 13. Minimum viable implementation sequence

1. Create a versioned `PlanningSessionSnapshot` artifact and require it for all planning sessions.
2. Create a canonical capability inventory snapshot builder at startup.
3. Create a versioned prompt pack for qwen.
4. Create a small grounding corpus:
   - schemas
   - policy summary
   - capability inventory
   - 10–20 validated plan examples
   - 10–20 failure/correction pairs
5. Implement deterministic draft validator/rewriter with explicit result categories:
   - VALID
   - REPAIRED_VALID
   - ESCALATE_CHATGPT
   - HARD_FAIL
6. Implement ChatGPT escalation payload contract.
7. Persist validated plans, failure cases, correction cases, and session snapshot references.
8. Integrate with Open WebUI as the interaction shell, with qwen using the prompt pack and the external planning pipeline performing validation/escalation.

## 14. What this solves

Before: qwen generates ad hoc plans that require manual correction.

After: qwen operates inside a fixed PEIS-grounded planning substrate:
- known capability surface
- known schemas
- fixed policy context
- curated examples
- deterministic repair gate
- ChatGPT only on exception path

This is intended to eliminate most manual babysitting while preserving governance and determinism.

## 15. Net result

The correct mental model is:

- **Open WebUI** = interface
- **qwen** = bounded structured drafter
- **validator/rewriter** = hard gate
- **ChatGPT** = adjudicating repair planner on exception
- **PEIS** = authority and executor

The next thing to lock is the artifact set for this environment:

1. `PlanningSessionSnapshot`
2. `CapabilityInventorySnapshot`
3. `PromptPackManifest`
4. `PlanningFailureCase`
5. `PlanningCorrectionCase`
6. `ValidatedPlanEnvelope`
