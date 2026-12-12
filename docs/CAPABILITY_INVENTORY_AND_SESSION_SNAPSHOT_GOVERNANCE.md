# PEIS — Capability Inventory and Session Snapshot Governance

**Document class:** Recovered architecture and artifact governance contract  
**Version:** 1.0  
**Status:** Historical session-freeze requirements recovered; dedicated capability snapshot implementation and formal schema remain outstanding  
**Scope:** Capability registry authority, immutable capability inventory snapshots, planning-session binding, stale-session detection, and determinism  
**Related documents:**
- `docs/PLANNING_CONTROL_PLANE_ARCHITECTURE.md`
- `docs/PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md`
- `docs/DETERMINISTIC_EXECUTION_AND_VALIDATION_CONTRACT.md`
- `docs/PLANNING_ARTIFACT_PERSISTENCE_AND_RETRIEVAL_LIFECYCLE.md`
- `docs/FORMAL_GOVERNANCE_LOCK_REGISTER.md`
**Primary historical source:**
- `extracted_chats/PEIS Environment Design_69c9e242-3c84-83e8-892b-6d71f5fdb7b9.md`
- `extracted_chats/PEIS Planning Review_69ce7d11-082c-83e8-9523-b2bf00c68cb2.md`
- `extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md`

---

## 1. Purpose

This document consolidates the PEIS design decisions governing the capability inventory and the immutable planning-session context.

The purpose is to ensure that every planning evaluation uses a known, fixed, reproducible action surface. A model must not invent capabilities, and validation must not depend on whichever capabilities happen to be registered at the instant validation runs.

The governing principle is:

> The live CapabilityRegistry is the source of truth. A CapabilityInventorySnapshot freezes a specific registry view. A PlanningSessionSnapshot binds the planning session to that frozen view.

These are three distinct concepts and must not be conflated.

This document preserves historically established requirements while distinguishing them from proposed schema details that were not formally locked in the recovered conversations.

## 2. Historical decisions

The PEIS Environment Design conversation explicitly established the following:

1. Capability inventory is refreshed on startup.
2. The resulting snapshot is bound for the planning session.
3. It is not refreshed before every user prompt unless startup state changes.
4. The canonical planning inputs include the capability inventory manifest, plan/action schemas, current policy snapshot, prompt-pack version, and curated examples.
5. The local model generates a structured draft; it does not become the authority for available actions.
6. Schema-constrained generation and the allowed action surface outrank prompt wording.
7. Prompt wording outranks retrieved prose.
8. Invalid action domains must be prevented architecturally where possible and rejected by PEIS validation if they still appear.
9. The capability snapshot, policy, grounding corpus, model, and prompt-pack versions are bound into the planning-session context.
10. If startup state changes, the session must be refreshed/rebound rather than silently using stale context.

The Planning Review subsequently identified the unfrozen capability snapshot as a determinism breakpoint: using a live registry means the same request may receive different legality outcomes as the registry changes.

The Planning Artifact Schema Specifications document records CapabilityInventorySnapshot as a required named artifact, but explicitly states that a complete historical field-level JSON Schema was not recovered. The proposed fields in that document are not represented here as historically locked fields.

## 3. Three distinct layers

### 3.1 CapabilityRegistry — live source of truth

The CapabilityRegistry contains the capabilities PEIS can dispatch.

A capability definition currently includes:

- action type;
- callable handler;
- whether human authorization is required;
- optional description.

The registry is an executable runtime object. Its handler callables are not serializable snapshot content and must not be copied into a planning artifact.

The registry remains the authoritative source for what PEIS has registered. It is not, by itself, a reproducible planning-session record.

### 3.2 CapabilityInventorySnapshot — frozen planning view

The CapabilityInventorySnapshot is a persisted, immutable description of the registered capability surface at a defined capture point.

It provides the authoritative answer to:

- which action types were available to the planning session;
- which capability definitions and versions were represented;
- which capability contracts constrained the generated plan;
- which capability inventory identity must be used when validating that plan.

The snapshot is a data artifact, not an executable registry. It must not contain executable code or grant authority beyond the capabilities registered by PEIS.

### 3.3 PlanningSessionSnapshot — session binding

The PlanningSessionSnapshot binds one planning session to the exact capability inventory snapshot and the rest of the planning environment.

Its role is to identify the immutable context under which generation and validation occur.

The session snapshot does not replace the capability inventory snapshot. It references it by stable identity.

A session snapshot must not be considered valid merely because it contains a non-empty capability snapshot ID. PEIS must resolve that ID, load the referenced artifact, and verify its identity and integrity.

## 4. Capability inventory lifecycle

The required lifecycle is:

```text
PEIS startup / startup-state refresh
              |
              v
       Build CapabilityRegistry
              |
              v
     Enumerate registered capabilities
              |
              v
     Canonicalize capability manifest
              |
              v
       Derive deterministic ID
              |
              v
   Persist immutable CapabilityInventorySnapshot
              |
              v
      Build PlanningSessionSnapshot
              |
              v
   Bind capability snapshot ID into session
              |
              v
     Generate and validate planning drafts
              |
              v
    Resolve action legality from the bound
       immutable snapshot — never live registry
```

### 4.1 Capture timing

The capability inventory is captured at startup or an explicit startup-state refresh.

It is not rebuilt for every prompt.

A session retains the same capability snapshot throughout its valid lifetime. A user prompt does not silently change the action surface.

### 4.2 Registry drift

If the live registry changes after the snapshot is created, PEIS must detect that the active session's registry basis is stale.

Examples include:

- a capability is registered;
- a capability is removed;
- a capability's version changes;
- an input or output contract changes;
- authorization requirements change;
- a capability's execution policy changes.

The exact registry fingerprint must cover all fields that materially affect planning legality or execution admission. A change that affects only non-semantic display text need not necessarily invalidate a session, but the canonical fingerprint policy must define that distinction explicitly.

When material drift is detected:

1. mark the current session stale for new planning;
2. do not silently update its existing snapshot;
3. do not validate new drafts against the changed live registry while claiming the old session context;
4. require an explicit startup refresh or stale-session rebind;
5. create a new CapabilityInventorySnapshot if the canonical capability content changed;
6. create a new PlanningSessionSnapshot with new determinism bindings;
7. preserve all old snapshots and artifacts unchanged.

Existing artifacts remain bound to the snapshot under which they were created. A new registry state must not retroactively change their meaning.

## 5. CapabilityInventorySnapshot content

### 5.1 Historically established minimum

The historical decisions establish that the artifact must:

- enumerate the registered capabilities;
- represent the allowed action surface;
- have a stable snapshot ID;
- be immutable;
- be bound into the PlanningSessionSnapshot;
- be bound into the Lock 16 DeterminismEnvelope;
- support generation constraints and validator legality checks;
- be held fixed for the session;
- support detection of live-registry drift.

The recovered historical source does not provide a complete final field-by-field JSON Schema for this artifact.

### 5.2 Proposed minimum schema

The following is a proposed implementation baseline, not a claim that every field was historically locked:

```json
{
  "schema_version": 1,
  "artifact_type": "capability_inventory_snapshot",
  "capability_inventory_snapshot_id": "cap_<deterministic_id>",
  "created_at_utc": "timestamp",
  "registry_version": "string",
  "registry_content_hash": "sha256:<digest>",
  "capabilities": [
    {
      "action_type": "string",
      "capability_version": "string",
      "description": "string",
      "requires_human_authorization": false,
      "input_schema_ref": "string",
      "output_schema_ref": "string",
      "execution_policy_ref": "string"
    }
  ]
}
```

The fields `registry_version`, `capability_version`, `input_schema_ref`, `output_schema_ref`, and `execution_policy_ref` are proposed contract elements. Their final representation must be reconciled with the actual capability definitions, action schemas, and policy architecture before a formal schema is adopted.

The exact field set must distinguish semantic execution/legality inputs from descriptive metadata. It must not hash unstable handler representations, memory addresses, or runtime object repr strings.

### 5.3 Canonicalization and identity

The snapshot identity must be derived from canonical capability content and the applicable schema version.

Before hashing:

- sort capability entries by canonical action identifier;
- canonicalize nested schema and policy references;
- normalize optional fields consistently;
- reject duplicate action types;
- exclude timestamps and other non-identity metadata;
- exclude executable handler objects;
- include every field that changes action legality, payload contract, authorization, or execution policy.

The same canonical capability inventory must produce the same snapshot ID.

The same snapshot ID must never resolve to different content.

A content change that affects the canonical capability contract must produce a new snapshot identity.

The hash algorithm and prefix format must be selected and standardized with the repository's broader artifact identity conventions. Do not treat the example `cap_` prefix or SHA-256 example above as a recovered historical lock.

## 6. PlanningSessionSnapshot contract

### 6.1 Purpose

A PlanningSessionSnapshot binds a planning session to the exact immutable planning environment in force before a model draft is generated.

The current repository schema requires:

- schema version;
- artifact type;
- planning-session snapshot ID;
- creation timestamp;
- capability inventory snapshot ID;
- policy snapshot ID;
- plan schema version;
- action schema version;
- prompt-pack version;
- grounding-corpus version;
- curated-examples set ID;
- correction-cases set ID;
- model provider and model ID;
- session ID;
- startup-state hash;
- creation reason.

The current session schema allows creation reasons:

- `startup`;
- `startup_refresh`;
- `stale_session_rebind`.

The exact snapshot must be immutable after creation.

### 6.2 Relationship to the determinism envelope

PlanningSessionSnapshot and DeterminismEnvelope are related but distinct artifacts/contracts.

The session snapshot binds the planning environment.

The determinism envelope binds all inputs that influence a particular evaluation and artifact identity.

The Lock 16 envelope explicitly includes:

- capability inventory snapshot ID;
- policy snapshot ID;
- prompt-pack version;
- model identity;
- evidence binding;
- execution configuration when model execution occurs;
- retrieval context when retrieval influences output.

The session snapshot must reference the same capability, policy, prompt, model, and other relevant context used by the evaluation. The evaluation envelope must not contradict the session snapshot.

The current repository has a material contract mismatch: the strict PlanningSessionSnapshot JSON Schema and builder do not include a nested `determinism_envelope`, while the planning runtime requires `session_snapshot["determinism_envelope"]`.

This must be resolved through a deliberate schema and API decision. Do not silently add an undeclared property to the strict schema, nor fabricate missing envelope fields.

### 6.3 Startup-state hash

The session snapshot builder accepts a `startup_state_hash`.

The exact canonical composition of this hash must be specified so that it represents the relevant startup environment, including the capability registry state and other startup-bound planning inputs.

It must not become an opaque substitute for the separately identified artifacts. PEIS must retain explicit references to the capability inventory, policy, schemas, prompt pack, corpus, examples, and model identity.

### 6.4 Snapshot validation

Before the planning runtime accepts a session snapshot, it must:

1. validate the snapshot against its exact versioned schema;
2. recompute and verify the snapshot's deterministic ID;
3. resolve the referenced CapabilityInventorySnapshot;
4. verify the capability snapshot's schema and content hash;
5. resolve and verify the policy snapshot;
6. verify plan and action schema versions are supported;
7. resolve and verify the prompt-pack manifest/version;
8. resolve and verify grounding and curated-example set references;
9. verify the declared model identity against the model selected for the run;
10. verify the startup-state and determinism bindings are internally consistent;
11. reject missing, stale, or contradictory references.

A missing or invalid required reference is not a reason to substitute the current live value. It is a validation failure under the applicable structural/HALT contract.

## 7. Generation and validation use

### 7.1 Generation

The model receives the capability surface associated with the bound session snapshot.

The generation layer should constrain the output to the known action types and their applicable schema contracts wherever supported.

The prompt pack may explain the capabilities and instruct the model how to use them, but prompt text cannot create or authorize a capability.

Retrieved examples and documentation may provide context, but they cannot override the frozen capability inventory.

### 7.2 Validation

The validator must resolve the snapshot ID in the supplied PlanningSessionSnapshot and use the exact capability entries in that immutable artifact.

The validator must not:

- rebuild a default registry;
- query the current live registry to decide legality for an existing session;
- accept an action merely because it exists in a different registry version;
- silently refresh the session snapshot;
- infer a missing capability from a retrieved example or model explanation.

If the referenced snapshot cannot be loaded or verified, validation cannot proceed as though the capability inventory were empty or unrestricted. The operation must fail under the applicable classification and stop-state rules.

### 7.3 Execution admission

Planning legality and execution availability are related but separate checks.

The validated plan is bound to the capability inventory snapshot used during planning.

At execution admission, PEIS must resolve each action through the controlled execution registry and establish that the current executable capability implementation is compatible with the plan's bound capability contract.

A snapshot is not itself executable code and cannot dispatch an action.

If the current execution registry no longer matches the capability contract under which the plan was validated, PEIS must reject or require a new evaluation according to the applicable governance policy. It must not silently reinterpret the old plan against a new action surface.

The exact compatibility/version policy between a historical planning snapshot and a currently deployed handler must be formalized with the execution contract.

## 8. Current repository implementation audit

This is a source-level comparison against the current default branch. It does not claim that tests were run during this document recovery.

### 8.1 Present

| Component | Source | Finding |
|---|---|---|
| Capability definition | `src/peis/execution/registry.py` | Present: action type, callable handler, authorization flag, optional description |
| CapabilityRegistry | `src/peis/execution/registry.py` | Present: explicit registration, duplicate rejection, lookup, sorted action-type listing |
| Registry serialization | `src/peis/execution/registry.py` | Present: `to_dict()` emits capability metadata, but does not define a versioned immutable artifact |
| PlanningSessionSnapshot builder | `src/peis/planning/snapshot.py` | Present: builds session snapshot and derives ID from canonical JSON |
| PlanningSessionSnapshot schema | `src/peis/planning/schemas/PlanningSessionSnapshotSchema_1.json` | Present: strict Draft 7 schema |
| Planning session contract prose | `docs/PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md` | Present: records the capability snapshot requirements and proposed minimum shape |

### 8.2 Missing or incomplete

1. **No dedicated CapabilityInventorySnapshot model was found.** There is no typed artifact model that validates the snapshot's fields and invariants.
2. **No dedicated CapabilityInventorySnapshot JSON Schema was found.** The planning schema directory contains the PlanningSessionSnapshot schema, but no capability inventory snapshot schema.
3. **No dedicated capability snapshot builder was found.** The registry can enumerate action types and serialize basic metadata, but no builder creates a canonical immutable inventory artifact and deterministic snapshot ID.
4. **No capability snapshot persistence path was found.** The planning ArtifactStore persists validated plans, failure cases, and correction cases. It does not provide a dedicated capability inventory snapshot store.
5. **PlanningSessionSnapshot binding is referential only.** The builder accepts a capability inventory snapshot ID but does not resolve or verify the referenced artifact.
6. **The validator does not use the bound capability snapshot.** `src/peis/planning/contracts.py` rebuilds the default registry and returns its live action types. Its `session_snapshot` argument is not used to resolve `capability_inventory_snapshot_id`.
7. **The planning validator's legality check is therefore not session-frozen.** `src/peis/planning/validate.py` calls that helper for allowed action types. Registry changes can change validation outcomes without changing the session snapshot.
8. **The execution CLI creates a registry at invocation time.** The repository does not demonstrate a verified compatibility check between that runtime registry and the capability inventory snapshot bound to the plan.
9. **No stale-session detector was found in the inspected planning path.** The snapshot schema lists `stale_session_rebind` as a creation reason, but a complete registry-drift detection and rebind lifecycle is not demonstrated.
10. **Snapshot schema validation and ID verification are not enforced by the snapshot builder itself.** The builder creates a dictionary and ID; the inspected path does not establish a complete artifact load/verify boundary.
11. **Session snapshot and runtime determinism expectations disagree.** The strict schema/builder omit the nested determinism envelope, but PlanningRuntime and the pipeline require it.
12. **The startup-state hash composition is not enforced by the builder.** It accepts a caller-supplied string and does not independently establish that it fingerprints the exact startup-bound artifacts.
13. **Registry serialization does not establish a complete capability contract.** The current `Capability` object has no explicit capability version, input/output schema reference, or execution-policy reference. These fields require deliberate design before the snapshot can claim to freeze every execution-relevant contract.
14. **No end-to-end test was found proving that a registry change leaves an existing session's validation result unchanged while making that session stale for new planning.**

### 8.3 Accurate implementation status

The repository has a working starting point: a live explicit CapabilityRegistry, a PlanningSessionSnapshot builder, and a strict PlanningSessionSnapshot schema.

It does not yet implement the full historical frozen-inventory lifecycle.

The accurate assessment is:

> PEIS can enumerate currently registered action types and can record a capability inventory snapshot ID in a planning-session artifact. It does not yet create, persist, validate, resolve, or enforce a dedicated immutable CapabilityInventorySnapshot. The planning validator currently uses a rebuilt live default registry, so action legality is not actually frozen to the session snapshot.

## 9. Required implementation sequence

Implementation should proceed in dependency order:

1. **Finalize capability contract fields.** Reconcile the actual Capability dataclass, action schemas, authorization rules, and execution policies. Decide which fields affect the canonical inventory identity.
2. **Define CapabilityInventorySnapshot schema v1.** Create a strict, versioned JSON Schema. Clearly distinguish historically required invariants from newly selected implementation fields.
3. **Implement a typed snapshot model and builder.** Enumerate the registry, reject duplicate/invalid entries, canonicalize entries, and derive a deterministic identity.
4. **Implement immutable persistence and retrieval.** Store snapshots by deterministic ID, verify content on read, and reject same-ID/different-content collisions.
5. **Implement registry fingerprinting.** Define the exact semantic registry view used for drift detection. Do not hash handler object reprs or process-specific data.
6. **Bind snapshot creation to startup lifecycle.** Create or reuse the correct immutable snapshot at startup; do not rebuild per prompt.
7. **Strengthen PlanningSessionSnapshot construction.** Resolve and verify all referenced artifacts before creating a session snapshot.
8. **Resolve the determinism-envelope mismatch.** Decide how the session snapshot and per-evaluation envelope are represented and validated without conflating their responsibilities.
9. **Replace live-registry planning legality.** Change the planning contract helper to resolve the exact session-bound CapabilityInventorySnapshot and return its allowed actions.
10. **Add stale-session detection.** Detect material registry drift, block new planning under the stale context, and require an explicit new session snapshot.
11. **Bind execution admission to capability compatibility.** Verify that runtime handlers match the capability contract/version used to validate the plan.
12. **Add deterministic lifecycle tests.** Cover canonical identity, order independence, duplicate rejection, immutable writes, tamper detection, snapshot resolution, and schema validation.
13. **Add registry-drift tests.** Prove that existing artifacts remain bound to their original snapshot, stale sessions cannot silently refresh, and a new session receives a new snapshot when material capability content changes.
14. **Add end-to-end planning/execution tests.** Prove that draft validation and execution admission use compatible, explicitly bound capability contracts.

## 10. Acceptance criteria

The capability inventory and session snapshot governance implementation is complete only when:

- the live CapabilityRegistry remains the source of truth;
- the snapshot builder enumerates the registered capability definitions deterministically;
- the CapabilityInventorySnapshot has a strict, versioned schema;
- the snapshot ID is derived from canonical semantic content;
- snapshots are immutable and persisted;
- the same snapshot ID can never resolve to different content;
- the session snapshot references a resolvable, verified capability snapshot;
- the session snapshot itself is schema-validated and its ID verified;
- startup refresh is the defined capture boundary;
- a session uses one fixed capability snapshot across its prompts;
- material registry drift is detected and marks the session stale;
- stale sessions cannot silently use a changed live registry;
- new startup/rebind contexts produce the correct new snapshot/session identities;
- planning legality is determined from the bound immutable snapshot;
- generation constraints use the same action surface;
- retrieved examples and prompt text cannot expand the capability inventory;
- execution admission verifies compatibility with the validated capability contract;
- all relevant policy, schema, prompt, model, evidence, and retrieval bindings remain consistent;
- all snapshot failures follow the applicable structural/HALT contract;
- tests prove the lifecycle and determinism guarantees.

---

## 11. Governance caveats and unresolved decisions

The following matters are intentionally not declared historically locked by this document:

1. The complete CapabilityInventorySnapshot field-level schema.
2. The exact capability-versioning strategy.
3. The precise representation of input/output schema references.
4. The exact execution-policy reference model for capabilities.
5. The canonical registry fingerprint algorithm and hash choice.
6. The precise boundary between semantic capability metadata and display-only metadata.
7. The exact compatibility policy for executing an older validated plan after a capability implementation changes.
8. The schema/API resolution for the nested determinism-envelope mismatch in PlanningSessionSnapshot.

These decisions must be resolved against the actual PEIS implementation and governance model. A proposed field in this document is not automatically a binding historical lock.

---

**End of Capability Inventory and Session Snapshot Governance.**
