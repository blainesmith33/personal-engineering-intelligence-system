# PEIS — Capability Authority, Registry, and Dispatch Enforcement Assessment

**Document class:** Historical governance recovery, capability architecture reconciliation, and implementation gap assessment  
**Version:** 1.0  
**Status:** Startup-frozen capability inventory is a historical requirement; dedicated snapshot artifact and end-to-end enforcement are not implemented in the inspected repository  
**Scope:** Capability ownership and authority, live registry, immutable inventory snapshots, session binding, registry drift, planning legality, runtime compatibility, execution admission, authorization, dispatch, and auditability  
**Related documents:**
- `docs/CAPABILITY_INVENTORY_AND_SESSION_SNAPSHOT_GOVERNANCE.md`
- `docs/DETERMINISTIC_EXECUTION_AND_VALIDATION_CONTRACT.md`
- `docs/PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md`
- `docs/PLANNING_CONTROL_PLANE_ARCHITECTURE.md`
- `docs/FORMAL_GOVERNANCE_LOCK_REGISTER.md`
- `docs/RETRIEVAL_DETERMINISM_AND_AUTHORITY_ENFORCEMENT_ASSESSMENT.md`
**Primary historical sources:**
- `extracted_chats/PEIS Environment Design_69c9e242-3c84-83e8-892b-6d71f5fdb7b9.md`
- `extracted_chats/PEIS Planning Review_69ce7d11-082c-83e8-9523-b2bf00c68cb2.md`
- `extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md`
- `extracted_chats/PEIS - IMP_69c96f01-a78c-83e8-8dc6-56418406f6f4.md`
- `extracted_chats/PEIS - IMP cont a_69c9a38e-4114-83e8-87f4-5f888dce02a6.md`

---

## 1. Executive finding

PEIS historically established a three-layer capability model:

1. **CapabilityRegistry:** the live, explicit source of truth for the executable capabilities registered by PEIS.
2. **CapabilityInventorySnapshot:** an immutable, persisted description of the exact capability surface captured at startup or explicit startup refresh.
3. **PlanningSessionSnapshot:** the immutable session binding that references the exact capability inventory snapshot and the other planning inputs.

These are distinct artifacts and responsibilities. The live registry is not a reproducible record of the action surface that a past plan was allowed to use. The session snapshot does not itself contain executable handlers. The capability inventory snapshot records the permitted capability contract but cannot dispatch code.

The historical Environment Design is explicit: enumerate capabilities at startup, build a canonical manifest, assign a snapshot ID, expose only that manifest for the full session, do not re-query the registry for every prompt, and mark the session stale if inventory drift is detected. The Planning Review separately identified live-registry validation as a determinism breakpoint and required snapshot-derived allowed actions.

The current repository contains a basic `CapabilityRegistry`, a `PlanningSessionSnapshot` builder/schema, a planning validator, a sequential executor, and an execution CLI. However, the inspected source does not contain a dedicated `CapabilityInventorySnapshot` model, schema, builder, persistence/resolver, or stale-session detector.

There is also a more immediate code defect: `src/peis/planning/contracts.py` calls `_register_default_capabilities(registry)`, but the current function in `src/peis/execution/cli.py` requires the keyword-only argument `repo_root`. As written, this call cannot successfully construct the registry and is expected to raise `TypeError` when invoked. In addition, the validator's conditional check can skip action membership enforcement when the allowed-action set is empty. This is a fail-open validation pattern, not a valid frozen-snapshot implementation.

At execution time, the CLI constructs a new registry and passes it directly to the executor. No persisted capability snapshot identity or compatibility verification is supplied to the executor. Human authorization is represented by booleans, and the executor does not independently enforce the step-level authorization flag or resolve a durable approval record.

**Accurate conclusion:** PEIS has an explicit runtime allow-list and a session-snapshot reference field, but it does not yet have a functioning, immutable, session-bound capability inventory lifecycle or a fully governed plan-to-dispatch authorization boundary.

## 2. Historical architecture and binding principles

### 2.1 The live registry is the source of truth

The historical rule states that the CapabilityRegistry is the only source of allowed actions. Capabilities are explicitly registered. Unknown actions must not be inferred, imported dynamically, or executed through fallback behavior.

The registry represents what the current PEIS runtime has registered. It is the operational source of truth for currently executable handlers, but it is not sufficient evidence of which capability definitions constrained an earlier planning session.

### 2.2 The inventory snapshot freezes the action surface

At startup or an explicit startup-state refresh, PEIS must:
1. enumerate registered capabilities;
2. build a canonical manifest;
3. derive a stable snapshot identity;
4. persist the immutable CapabilityInventorySnapshot;
5. expose that snapshot as the session's allowed action surface.

During the session:
- do not mutate the visible capability surface;
- do not query the live registry for every prompt;
- do not silently substitute a changed registry;
- if material inventory drift is detected, mark the session stale and require a new startup snapshot/rebind.

The capability snapshot is used by generation constraints and validation. It must be resolved by ID and integrity-checked, not trusted merely because the session snapshot contains a non-empty ID.

### 2.3 The session snapshot binds the planning environment

PlanningSessionSnapshot records which capability snapshot and other canonical planning inputs were in force when planning began.

The historical invariants include:
- no local-model planning without a valid PlanningSessionSnapshot;
- the snapshot is immutable once created;
- drafts, validation reports, correction cases, escalations, and validated plans produced in the session reference it or its component IDs;
- capability inventory, policy, schema, prompt-pack, model, or grounding-corpus changes require a new snapshot;
- a snapshot is authoritative about planning context, not execution results or external-world state.

A new registry state must not retroactively alter an old snapshot or change the meaning of an artifact already bound to it.

### 2.4 Authority ordering

The recovered Environment Design establishes this precedence:
1. schemas and the machine-readable allowed action surface;
2. prompt instructions;
3. retrieved prose/examples.

The local model is a structured draft generator, not the authority for which capabilities exist. A prompt cannot create a capability. Retrieved examples cannot expand the frozen inventory. The validator remains the authority gate.

## 3. Three-layer model and boundaries

| Layer | Responsibility | Must not do |
|---|---|---|
| Live CapabilityRegistry | Hold explicitly registered executable capability definitions and handlers | Serve as an unversioned substitute for a historical planning snapshot |
| CapabilityInventorySnapshot | Freeze the serializable semantic capability contract at a capture point | Contain callable handlers or execute actions |
| PlanningSessionSnapshot | Bind a planning session to exact immutable input artifacts | Silently refresh or redefine its referenced capability snapshot |
| Planning validator | Check candidate action types against the resolved session-bound inventory | Query a different live registry or infer missing capabilities |
| Execution admission/dispatcher | Verify the validated plan and resolve compatible current handlers under current authority and stop-state | Dispatch merely because a PlanRecord parses or a handler exists |

The snapshot is a data artifact. It does not grant new authority; it records the capability surface PEIS had already registered. Runtime dispatch remains controlled by the executable registry and the execution authorization boundary.

## 4. Capability contract and identity

### 4.1 Current Capability definition

The inspected `src/peis/execution/registry.py` defines a frozen dataclass with:
- `action_type`;
- callable `handler`;
- `requires_human_authorization` boolean;
- optional `description`.

The registry:
- rejects duplicate action types;
- resolves known action types;
- rejects unknown action types;
- lists action types in sorted order;
- serializes action type, authorization flag, and description through `to_dict()`;
- does not permit dynamic imports, fallback execution, or implicit action behavior.

This is a useful explicit allow-list. It is not yet a complete versioned capability contract.

### 4.2 Fields that affect capability identity

A future snapshot identity must be derived from canonical, serializable, semantic capability data. At minimum, the contract must identify all data that changes:
- whether an action is permitted;
- the action's input/payload schema;
- the action's output/result contract;
- human approval requirements;
- execution policy, scope, or side-effect classification;
- the implementation compatibility/version required for safe dispatch.

The current Capability dataclass does not explicitly model capability version, input schema reference, output schema reference, execution-policy reference, side-effect classification, or implementation compatibility identity. These are design gaps to resolve, not historical fields to silently assume.

The callable handler itself must not be serialized or hashed through `repr(handler)`, object identity, memory address, or other process-specific representation. A stable implementation/build identifier or explicitly governed capability version is needed if handler changes must invalidate execution compatibility.

### 4.3 Canonicalization and deterministic identity

The canonical snapshot builder must:
- reject duplicate action identifiers;
- sort entries by canonical action type;
- normalize optional fields consistently;
- canonicalize nested schema/policy references;
- include every execution-relevant contract field;
- exclude timestamps and other non-identity metadata;
- exclude handler objects and unstable runtime representations;
- use a documented schema version and repository-standard hash/ID convention.

Identical semantic capability inventories must produce identical snapshot IDs regardless of registration order. Any material capability-contract change must produce a new snapshot ID. A snapshot ID must never resolve to different content.

The exact hash algorithm, ID prefix, and final field-level schema were not historically locked in the recovered chats. They require an explicit implementation decision and versioned schema.

## 5. Startup capture, persistence, and drift

### 5.1 Required lifecycle

The recovered startup lifecycle is:

```text
PEIS startup / explicit startup refresh
                 |
                 v
       Build live CapabilityRegistry
                 |
                 v
      Enumerate registered capabilities
                 |
                 v
      Canonicalize semantic manifest
                 |
                 v
       Derive deterministic snapshot ID
                 |
                 v
  Persist immutable CapabilityInventorySnapshot
                 |
                 v
      Build PlanningSessionSnapshot
                 |
                 v
     Bind capability snapshot ID to session
                 |
                 v
      Generate and validate session drafts
```

Snapshot creation is not a per-prompt operation. A prompt cannot silently change the session's action surface.

### 5.2 Immutable persistence

The capability snapshot store must:
- write by deterministic snapshot ID;
- validate against a strict versioned schema before persistence;
- use atomic publication;
- reject a same-ID/different-content collision;
- resolve records by exact ID;
- verify schema, canonical content hash, and ID on read;
- preserve old snapshots indefinitely under the applicable retention policy;
- never overwrite an existing snapshot to represent a new registry state.

A failed or incomplete snapshot write prevents session creation. A missing or corrupt referenced snapshot prevents planning from starting.

### 5.3 Registry drift detection

The runtime must compare the current live registry's canonical semantic fingerprint with the fingerprint captured by the active session snapshot.

Material drift includes:
- capability added or removed;
- action identifier changed;
- capability contract/version changed;
- input/output schema changed;
- authorization requirement changed;
- execution policy or side-effect classification changed;
- implementation compatibility identity changed where relevant to dispatch.

Display-only metadata may be excluded only if the canonical fingerprint policy explicitly declares it non-semantic.

On material drift:
1. mark the active session stale for new planning;
2. block new drafts under that stale session;
3. do not mutate the existing snapshot;
4. do not validate new work against the new live registry while claiming the old session binding;
5. require explicit startup refresh or stale-session rebind;
6. persist a new capability snapshot if canonical capability content changed;
7. create a new PlanningSessionSnapshot and determinism context;
8. preserve old snapshots and old plans unchanged.

Existing validated plans remain bound to the snapshot under which they were validated. Whether an old plan can still execute is a separate compatibility and current-authorization decision; it is never decided by silently rewriting its historical snapshot.

## 6. Planning-session binding and validation

### 6.1 Resolve, do not merely trust, the ID

The current PlanningSessionSnapshot builder accepts `capability_inventory_snapshot_id` and includes it in the deterministic session ID. That is referential binding only. It does not resolve the ID or verify that the referenced snapshot exists and matches its content hash.

Before a session is accepted, PEIS must:
- validate the session snapshot against its exact versioned schema;
- recompute and verify its deterministic identity;
- resolve the referenced capability snapshot;
- verify that snapshot's schema, identity, and content hash;
- resolve and verify the other required session-bound artifacts;
- confirm the capability snapshot is consistent with the startup-state fingerprint;
- reject missing, stale, corrupt, or contradictory bindings.

### 6.2 Planning legality must use the frozen snapshot

For each draft:
- load the exact capability snapshot referenced by the session;
- validate the snapshot before use;
- derive the allowed action set from that artifact;
- validate every draft action against that set;
- reject unknown actions;
- do not query the live registry to determine historical planning legality;
- do not let prompt text or retrieved examples expand the set.

If the snapshot cannot be resolved or verified, validation must stop. It must not treat an empty allowed-action set as “no restrictions.”

### 6.3 Current source-level defect in planning contracts

The inspected `src/peis/planning/contracts.py` contains:

```python
def get_allowed_action_types(session_snapshot):
    registry = CapabilityRegistry()
    _register_default_capabilities(registry)
    return set(registry.list_action_types())
```

But `src/peis/execution/cli.py` currently defines `_register_default_capabilities(registry, *, repo_root)`. The `repo_root` keyword-only argument is required. The call in `contracts.py` omits it.

Therefore, the current implementation does not reliably return a live action set: when invoked, this call is expected to raise a `TypeError`. It also does not use `session_snapshot` to resolve a CapabilityInventorySnapshot.

A second defect exists in `src/peis/planning/validate.py`: action membership is checked only under:

```python
if allowed_action_types and action_type not in allowed_action_types:
    ...
```

If the allowed set is empty, the membership check is skipped. An empty set must mean that no actions are allowed or that required authority data is missing and validation must fail—not that action restrictions disappear.

This is a critical fail-closed requirement. The validator must distinguish:
- a successfully resolved, valid inventory containing zero capabilities;
- a missing or invalid snapshot;
- a valid non-empty inventory.

All three states must be explicit. Neither missing data nor an empty set may result in unrestricted action acceptance.

## 7. Execution admission and runtime compatibility

### 7.1 Planning validity is not execution authorization

The planning snapshot answers which capability contracts constrained the plan. It is not an executable registry and does not authorize dispatch.

Before execution, PEIS must establish:
- the plan is a recognized, immutable, schema-valid PEIS artifact;
- the plan's planning-session and capability-snapshot bindings resolve;
- the current execution context is not HALTed or conflicted;
- the plan's authority, evidence, policy, and determinism bindings remain valid;
- current human approval is present where required;
- each requested action is in the plan's bound capability inventory;
- the current registered handler is compatible with that capability contract;
- the action payload satisfies the current compatible input schema;
- the handler is resolved only through the controlled CapabilityRegistry.

A handler being present in today's registry is not sufficient to authorize a plan that was validated under a different capability snapshot.

### 7.2 Compatibility policy is unresolved

The repository has not formalized whether an older plan may execute against a newer handler implementation. The safe design must not silently assume compatibility.

A versioned compatibility decision should compare:
- planned capability action identifier;
- snapshot capability contract/version;
- current registry capability contract/version;
- input/output schema identity;
- authorization requirements;
- execution policy and side-effect classification;
- stable implementation/build identity where required.

If compatibility cannot be established, dispatch must be blocked pending a new evaluation or an explicit governed compatibility decision. The exact migration/compatibility policy needs a documented versioned decision.

### 7.3 Execution CLI current behavior

The inspected `src/peis/execution/cli.py`:
1. loads a PlanRecord from a caller-supplied JSON path;
2. creates a new CapabilityRegistry at invocation time;
3. registers the default capabilities;
4. calls `execute_plan_record(registry=registry, plan_record=plan_record)`;
5. converts and persists the execution result after the executor returns.

The CLI does not visibly resolve a ValidatedPlanEnvelope or a CapabilityInventorySnapshot, compare registry identity with the plan's bound snapshot, or perform the required compatibility check before dispatch.

The runtime registry is therefore a fresh executable allow-list, but it is not demonstrated to be the same capability contract that authorized planning.

## 8. Human authorization and per-step enforcement

### 8.1 Current implementation

The current Capability definition has `requires_human_authorization`. The PlanRecord has a plan-level `human_authorized` boolean. PlanStep also has `requires_human_authorization`.

The registry's `execute_capability` checks the registered capability's authorization flag against the plan-level boolean supplied by the executor.

The executor passes the step-level `requires_human_authorization` value into the handler payload, but does not independently enforce it. A handler receiving a descriptive boolean is not an authorization gate.

### 8.2 Required rule

The relationship among capability-level, step-level, and plan-level authorization must be explicit and conservative.

At minimum:
- if the registered capability requires authorization, approval is mandatory;
- if the plan step requires authorization, approval is mandatory;
- a plan-level boolean alone must not stand in for an approval record;
- approval must be bound to the exact plan/step/action and relevant context;
- approval must be verified at dispatch time;
- approval for one step must not authorize another step or a changed payload;
- revoked, expired, stale, or mismatched approval must block dispatch.

A suitable future design is a durable, immutable HumanAuthorizationRecord with a stable ID and bindings to the plan, step, action, payload or payload hash, approver identity/authority, policy context, decision, and timestamp/validity semantics. This is a recommended implementation direction, not a claim that the historical chats finalized that exact schema.

## 9. GA authority, capability ownership, and governance boundary

The recovered PEIS architecture assigns governance and decision authority to the applicable GA contracts; the execution registry is not an independent authority source.

Capability ownership must therefore be explicit:
- which PEIS subsystem/GA owns the capability contract;
- which authority class may request it;
- whether it is read-only, supporting, decision-bearing, or side-effecting;
- whether human approval is mandatory;
- which policy and evidence conditions apply;
- whether it can mutate PEIS state or external state;
- what execution result and audit evidence it must emit.

The CapabilityRegistry should enforce registration and dispatch mechanics. It must not independently grant policy authority, promote an artifact, resolve a conflict, override HALT, or bypass the GA authority model.

A registered handler is not automatically permitted for every operation. Registry membership is necessary for dispatch, but operation-specific authority and policy checks remain necessary.

The precise GA-to-capability ownership schema was not recovered as a finalized field-level artifact in the inspected historical material. It must be reconciled with the existing authority contracts rather than invented or embedded as an informal label.

## 10. Current repository implementation audit

This assessment is based on static inspection of the current default branch. Tests were not executed as part of this document recovery.

### 10.1 Present components

| Component | Source | Finding |
|---|---|---|
| Capability definition | `src/peis/execution/registry.py` | Present; action type, handler, human-authorization flag, description |
| CapabilityRegistry | `src/peis/execution/registry.py` | Present; explicit registration, duplicate rejection, lookup, sorted action listing |
| Registry serialization | `src/peis/execution/registry.py` | Present; basic metadata only, not a versioned snapshot artifact |
| PlanningSessionSnapshot builder | `src/peis/planning/snapshot.py` | Present; deterministic ID from canonical body |
| PlanningSessionSnapshot schema | `src/peis/planning/schemas/PlanningSessionSnapshotSchema_1.json` | Present; strict Draft 7 schema |
| Planning validator | `src/peis/planning/validate.py` | Present; action legality delegated to contracts helper |
| Planning contracts helper | `src/peis/planning/contracts.py` | Present, but does not use the supplied snapshot and has a helper-call signature defect |
| PlanRecord | `src/peis/plan_record.py` | Present; authority/evidence/determinism/stop-state checks and plan-level boolean |
| PlanStep | `src/peis/plan_record.py` | Present; step-level authorization flag |
| Plan executor | `src/peis/execution/executor.py` | Present; sequential dispatch through registry |
| Execution CLI | `src/peis/execution/cli.py` | Present; builds a new registry at invocation time and dispatches |

### 10.2 Missing or incomplete components

| Requirement | Finding |
|---|---|
| CapabilityInventorySnapshot typed model | Not found |
| CapabilityInventorySnapshot strict schema | Not found in the inspected planning schema directory |
| Canonical snapshot builder | Not found |
| Immutable snapshot persistence/store | Not found |
| Read-by-ID snapshot resolver and hash verification | Not found |
| Canonical semantic registry fingerprint | Not demonstrated |
| Startup capture integration | Not demonstrated |
| Stale-session detector/rebind lifecycle | Not demonstrated |
| Planning legality resolved from session-bound snapshot | Not implemented |
| Fail-closed handling for missing/empty action inventory | Not implemented correctly |
| Execution registry-to-snapshot compatibility check | Not demonstrated |
| Validated-plan artifact admission by identity | Not demonstrated in the CLI entry path |
| Durable human approval artifact | Not found |
| Independent step-level approval enforcement | Not implemented in executor |
| GA/capability ownership binding | Not demonstrated in the Capability model |
| Snapshot drift and dispatch compatibility tests | Not found in the inspected contract coverage |

### 10.3 Additional session snapshot mismatch

The strict PlanningSessionSnapshot schema and current builder do not include a nested `determinism_envelope`, while the planning pipeline requires `session_snapshot["determinism_envelope"]`.

This is a separate contract mismatch that affects the complete capability/session lifecycle. The resolution must deliberately reconcile the session snapshot and evaluation-level determinism envelope. It must not be hidden by injecting undeclared properties or weakening the strict schema.

### 10.4 Accurate status statement

The repository has a useful explicit runtime registry, a session snapshot builder/schema, and a sequential executor. It does not yet implement the immutable capability inventory artifact or the complete frozen-session and execution-compatibility contract.

The planning validator currently cannot be relied upon to enforce the session-bound action surface: its contracts helper does not resolve the snapshot and invokes the default registration helper with a missing required argument. Its empty-set conditional also creates a fail-open path.

The execution CLI constructs a new runtime registry without proving compatibility with the planning snapshot. Human authorization is only partially enforced.

## 11. Required implementation sequence

Implementation should proceed in dependency order:

1. **Finalize the capability contract.** Define the semantic fields required to identify capability action, version, input/output schemas, authorization, execution policy, side-effect scope, and implementation compatibility.
2. **Define CapabilityInventorySnapshot schema v1.** Make it strict and versioned; distinguish historically required invariants from newly selected field names.
3. **Implement a typed snapshot model and canonical builder.** Enumerate the live registry, reject duplicates, canonicalize semantic content, and derive deterministic identity.
4. **Implement immutable persistence and resolution.** Add atomic writes, collision rejection, read-by-ID, schema validation, content-hash verification, and ID recomputation.
5. **Define canonical registry fingerprinting.** Exclude handlers and process-specific data; include every semantic field that affects planning or execution.
6. **Integrate startup capture.** Create/reuse the correct snapshot at startup or explicit refresh; bind it into the session before any draft generation.
7. **Validate session snapshot references.** Resolve and verify the capability snapshot and all other required inputs before accepting the session.
8. **Resolve the determinism-envelope mismatch.** Define the relationship between session-level context and per-evaluation envelope without conflating them.
9. **Replace live-registry planning legality.** Make validation derive allowed actions exclusively from the verified session-bound snapshot.
10. **Fix fail-open validation.** Missing, invalid, and valid-empty inventory states must all fail closed and be distinguishable.
11. **Implement stale-session detection.** Material live-registry drift blocks new planning under the old session and requires explicit rebind.
12. **Implement execution compatibility checks.** Compare each plan-bound capability contract with the currently registered executable handler contract before any dispatch.
13. **Create the validated-plan admission boundary.** Resolve the immutable validated artifact by ID, verify bindings and integrity, then construct the canonical executable PlanRecord.
14. **Formalize human approval.** Resolve capability-level, step-level, and plan-level requirements against explicit durable approval evidence at dispatch time.
15. **Bind capability ownership and authority.** Ensure registration is not treated as a grant of operation-specific policy/GA authority.
16. **Add deterministic unit and lifecycle tests.** Cover registration order, duplicate rejection, canonical identity, immutable writes, tampering, missing snapshots, empty inventories, drift, stale sessions, and explicit rebind.
17. **Add execution boundary tests.** Cover incompatible handler versions, unknown actions, changed payload contracts, authorization mismatch/revocation, HALT, and no-dispatch conditions.
18. **Add end-to-end tests.** Prove startup capture → session binding → draft generation → snapshot-based validation → validated artifact → execution admission → compatible dispatch → persisted result.

## 12. Acceptance criteria

The capability authority and dispatch lifecycle is complete only when:
- the live registry remains the explicit source of executable handlers;
- capability definitions have complete, versioned semantic contracts;
- a strict CapabilityInventorySnapshot schema exists;
- startup capture produces a deterministic immutable snapshot;
- registration order does not change the snapshot ID;
- snapshots are persisted, resolvable, integrity-verified, and immutable;
- session snapshots reference a resolvable, verified capability snapshot;
- no planning draft begins without a valid session snapshot;
- generation and validation use the same frozen action surface;
- missing or empty inventory cannot disable action membership checks;
- material registry drift marks the session stale;
- stale sessions cannot silently adopt new capabilities;
- a new session receives the correct new snapshot and determinism identity;
- retrieved examples and prompt text cannot expand capabilities;
- execution admission resolves the original plan and snapshot bindings;
- the current handler is proven compatible with the capability contract used during planning;
- capability-level and step-level authorization requirements are independently enforced;
- human approval is explicit, durable, correctly scoped, and checked at dispatch;
- GA authority and current policy remain controlling;
- HALT/conflict state blocks dispatch at the execution boundary;
- every failure path prevents unauthorized progression and leaves an auditable result;
- tests prove the full lifecycle and no-dispatch guarantees.

## 13. Decisions intentionally not claimed as historically locked

The following require explicit design decisions before implementation:
1. Complete CapabilityInventorySnapshot field-level schema.
2. Capability semantic versioning and implementation/build identity strategy.
3. Input/output schema reference format.
4. Execution-policy and side-effect classification representation.
5. Canonical fingerprint and hash algorithm.
6. Display-only versus identity-affecting metadata.
7. Backward compatibility rules for old plans and newer handler implementations.
8. Exact GA-to-capability ownership schema.
9. Durable HumanAuthorizationRecord schema and revocation/expiry semantics.
10. Exact startup refresh and session-rebind orchestration API.
11. Formal schema/API resolution for the PlanningSessionSnapshot/determinism-envelope mismatch.

A recommendation in this assessment is not a retroactive historical lock. Each unresolved decision must be explicitly approved and versioned through PEIS governance before it becomes binding.

---

## 14. Final assessment

PEIS's historical design is clear: the registry defines what the current runtime can execute; a startup-frozen inventory snapshot records exactly which capability contracts were available to a planning session; and the session snapshot binds all planning work to that immutable view. Validation must use the frozen snapshot, while execution must independently prove that the current handler is compatible and authorized.

The current implementation has only the first and partial pieces of this design. The snapshot artifact itself is missing. Planning validation is not snapshot-bound and currently contains both a helper-signature defect and a fail-open empty-set condition. Execution rebuilds a registry at invocation time without a snapshot compatibility check. Human authorization is represented by booleans rather than independently verifiable approval evidence, and the step-level flag is not enforced by the executor.

**The central unresolved safety boundary is the transition from a plan that was once validated to a capability handler that is about to execute now.** PEIS must prove both historical planning legality and current execution compatibility/authorization before dispatch. Neither a matching action name nor the presence of a handler is sufficient.

No source files were modified and no tests were run for this document. Findings are based on static inspection of the repository source, schemas, governance documents, and historical chat exports listed above.

---

**End of Capability Authority, Registry, and Dispatch Enforcement Assessment.**
