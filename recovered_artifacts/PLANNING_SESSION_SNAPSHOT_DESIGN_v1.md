# PlanningSessionSnapshot — Step 1 Design Specification

**Source conversation:** PEIS Environment Design  
**Historical scope:** Design for the first planning-session persistence artifact  
**Status in source conversation:** Design was established; implementation instructions followed separately.

## Purpose

Create an authoritative artifact named `PlanningSessionSnapshot`.

Its job is to bind the planning environment to a fixed, replayable session state before any local-model draft generation occurs.

This is not:
- a plan
- a chat/session transcript
- a record of user request content

It is the deterministic planning envelope for one planning session.

## Required invariants

1. **No planning without a snapshot.** A qwen draft must not be generated unless a valid `PlanningSessionSnapshot` exists first.
2. **Snapshot is immutable.** Once created, the snapshot is never edited in place.
3. **Snapshot binds the planning session.** All draft plans, validation reports, correction cases, escalations, and validated plan envelopes produced in that session must reference `planning_session_snapshot_id`.
4. **Snapshot is authoritative for planning context only.** It is authoritative about the planning environment, not execution results or external world state.
5. **Session drift invalidates reuse.** If capability inventory, policy snapshot, schema version, prompt pack version, model version, or grounding corpus version changes, a new snapshot must be created.

## Canonical role in the pipeline

1. build `PlanningSessionSnapshot`
2. normalize planning request
3. generate qwen draft against snapshot
4. validate/repair against snapshot
5. escalate to ChatGPT if needed against snapshot
6. emit validated plan bound to snapshot
7. execute through PEIS

## Exact field set

```json
{
  "schema_version": 1,
  "artifact_type": "planning_session_snapshot",
  "planning_session_snapshot_id": "pss_...",
  "created_at_utc": "2026-04-02T13:00:00Z",
  "capability_inventory_snapshot_id": "cis_...",
  "policy_snapshot_id": "pol_...",
  "plan_schema_version": 1,
  "action_schema_version": 1,
  "prompt_pack_version": "prompt_pack_v1",
  "grounding_corpus_version": "grounding_corpus_v1",
  "curated_examples_set_id": "examples_...",
  "correction_cases_set_id": "corrections_...",
  "model": {
    "provider": "ollama",
    "model_id": "qwen2.5:3b",
    "model_revision": "optional_if_known",
    "model_hash": "optional_if_known"
  },
  "session": {
    "session_id": "sess_...",
    "startup_state_hash": "sha256_or_blake3_...",
    "created_reason": "startup"
  }
}
```

## Field semantics

### Top-level identity
- `schema_version`: version of the snapshot schema itself.
- `artifact_type`: fixed canonical type string.
- `planning_session_snapshot_id`: deterministic artifact ID for this snapshot.
- `created_at_utc`: creation timestamp.

### Authoritative planning bindings
- `capability_inventory_snapshot_id`: locks the available action surface.
- `policy_snapshot_id`: locks the planning governance and constraints.
- `plan_schema_version`: locks the expected plan structure.
- `action_schema_version`: locks the allowed step/action contract.

### Prompt and grounding bindings
- `prompt_pack_version`: locks the role contract and drafting instructions.
- `grounding_corpus_version`: locks the retrieval/grounding substrate version.
- `curated_examples_set_id`: locks the valid-plan examples eligible for use.
- `correction_cases_set_id`: locks the known failure/correction instructional set.

### Model binding
- `model.provider`: e.g. `ollama`.
- `model.model_id`: e.g. `qwen2.5:3b`.
- `model.model_revision`: optional if a local revision can be identified.
- `model.model_hash`: optional but preferred if computable.

### Session metadata
- `session.session_id`: human-usable session identifier.
- `session.startup_state_hash`: hash of startup environment inputs used to create the snapshot.
- `session.created_reason`: for v1, normally `startup`.

## Minimum vs preferred fields

### Hard-required in v1
- `schema_version`
- `artifact_type`
- `planning_session_snapshot_id`
- `created_at_utc`
- `capability_inventory_snapshot_id`
- `policy_snapshot_id`
- `plan_schema_version`
- `action_schema_version`
- `prompt_pack_version`
- `grounding_corpus_version`
- `curated_examples_set_id`
- `correction_cases_set_id`
- `model.provider`
- `model.model_id`
- `session.session_id`
- `session.startup_state_hash`
- `session.created_reason`

### Optional in v1
- `model.model_revision`
- `model.model_hash`

## ID derivation rule

Derive the ID from canonicalized contents, excluding the ID field itself.

Conceptual form:

```text
planning_session_snapshot_id =
  make_planning_session_snapshot_id(
    canonical_json({
      schema_version,
      artifact_type,
      capability_inventory_snapshot_id,
      policy_snapshot_id,
      plan_schema_version,
      action_schema_version,
      prompt_pack_version,
      grounding_corpus_version,
      curated_examples_set_id,
      correction_cases_set_id,
      model,
      session
    })
  )
```

The source discussion distinguished two choices:
- include `session.session_id` to obtain uniqueness for identical startup inputs;
- exclude it for pure environment identity.

**Recommendation recorded in the source:** use environment identity, not arbitrary chat identity. Derive the ID from actual planning bindings, not a random session label. Keep `session.session_id` as descriptive metadata.

## Canonical semantics

The artifact means:

> During this planning session, the allowed capability surface, policy context, schema surface, grounding substrate, example set, correction set, and drafting model were exactly these.

## Explicit exclusions

Do not put these into `PlanningSessionSnapshot`:
- user request text
- generated drafts
- validation results
- ChatGPT escalation content
- execution results
- broad chat history
- raw retrieved passages
- mutable runtime counters

Those belong in other artifacts.

## Recommended full example

```json
{
  "schema_version": 1,
  "artifact_type": "planning_session_snapshot",
  "planning_session_snapshot_id": "pss_6d6b69d6e54c2e5c",
  "created_at_utc": "2026-04-02T13:00:00Z",
  "capability_inventory_snapshot_id": "cis_2fb8de7f9a2f5e12",
  "policy_snapshot_id": "pol_8c13d1d7b4ae9031",
  "plan_schema_version": 1,
  "action_schema_version": 1,
  "prompt_pack_version": "prompt_pack_v1",
  "grounding_corpus_version": "grounding_corpus_v1",
  "curated_examples_set_id": "examples_a74b1c92ef3d",
  "correction_cases_set_id": "corrections_4bb7291ac0d2",
  "model": {
    "provider": "ollama",
    "model_id": "qwen2.5:3b",
    "model_revision": null,
    "model_hash": null
  },
  "session": {
    "session_id": "planning_startup_20260402T130000Z",
    "startup_state_hash": "b3_43f92d1f8714fb0fa2f9a3b1e5d1d2f7dca1c2d8b37811f974c0d9d23cf4f11a",
    "created_reason": "startup"
  }
}
```

## Relationship to later artifacts

These later artifacts should all carry `planning_session_snapshot_id`:

- `PlanningRequest`
- `DraftPlan`
- `ValidationReport`
- `CorrectionCase`
- `ValidatedPlanEnvelope`

## Minimal schema rules

- `artifact_type` must equal `planning_session_snapshot`.
- `schema_version` must equal `1`.
- `created_at_utc` must be RFC3339/ISO8601 UTC.
- `plan_schema_version` must be integer >= 1.
- `action_schema_version` must be integer >= 1.
- `prompt_pack_version` must be a non-empty string.
- `grounding_corpus_version` must be a non-empty string.
- `model.provider` must be a non-empty string.
- `model.model_id` must be a non-empty string.
- `session.created_reason` v1 enum: `startup`, `startup_refresh`, `stale_session_rebind`.

## Strict v1 recommendation

Keep the schema flat and boring. Do not add:
- nested retrieval manifests
- dynamic tool inventories
- per-request bindings
- optional policy overlays
- chat frontend metadata

Those can be added later if needed.

## Lock recommendation recorded in source

- Canonical artifact type: `planning_session_snapshot`
- Canonical ID field: `planning_session_snapshot_id`
- Required references: capability inventory snapshot, policy snapshot, plan schema version, action schema version, prompt pack version, grounding corpus version, curated examples set, correction cases set, model identity, startup state hash.
- Core invariant: no local-model planning without a valid `PlanningSessionSnapshot`.

## Immediate implementation sequence recorded in source

1. Create the schema for `PlanningSessionSnapshot`.
2. Create the builder function that materializes it at startup.
3. Persist it before any qwen call occurs.
