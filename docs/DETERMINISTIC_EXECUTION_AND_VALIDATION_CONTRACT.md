# PEIS — Deterministic Execution and Validation Contract

**Document class:** Recovered validation and execution contract  
**Version:** 1.0  
**Status:** Historical governance and execution decisions consolidated; implementation conformance incomplete  
**Scope:** Planning validation, deterministic repair, validated-plan admission, execution authorization, capability dispatch, execution results, and stop-state enforcement  
**Related documents:**
- `docs/PLANNING_CONTROL_PLANE_ARCHITECTURE.md`
- `docs/PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md`
- `docs/PLANNING_ARTIFACT_PERSISTENCE_AND_RETRIEVAL_LIFECYCLE.md`
- `docs/FORMAL_GOVERNANCE_LOCK_REGISTER.md`
- `docs/MULTI_AGENT_OPERATING_AND_CONFLICT_RESOLUTION_CONTRACT.md`
**Primary historical sources:**
- `extracted_chats/PEIS Planning Review_69ce7d11-082c-83e8-9523-b2bf00c68cb2.md`
- `extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md`
- `extracted_chats/PEIS - IMP_69c96f01-a78c-83e8-8dc6-56418406f6f4.md`
- `extracted_chats/PEIS - IMP cont a_69c9a38e-4114-83e8-87f4-5f888dce02a6.md`
- `extracted_chats/PEIS Environment Design_69c9e242-3c84-83e8-892b-6d71f5fdb7b9.md`

---

## 1. Purpose

This document defines the contract between untrusted model-generated planning output, PEIS validation, canonical plan artifacts, and the separately governed execution subsystem.

It consolidates decisions that were previously distributed across the planning review, project index, implementation conversations, and execution-result design discussion.

The central rule is:

> A model may propose a plan. Only PEIS may validate it. Only the governed execution boundary may execute an admissible, authorized plan.

This document does not replace the planning artifact schemas or the Planning Control Plane architecture. It defines the validation and execution behavior those components must enforce.

## 2. The two-gate architecture

PEIS must preserve two separate decisions.

### Gate 1 — Planning validation

Determines whether a candidate plan:

- conforms to the canonical plan schema;
- contains only permitted fields and structures;
- uses action types in the session-bound capability inventory;
- is consistent with the applicable policy and authority context;
- has complete and consistent evidence and determinism bindings;
- preserves the user's objective and explicit constraints.

The output is a validation classification and, only when valid, a canonical validated plan artifact.

### Gate 2 — Execution authorization

Determines whether a validated plan may be dispatched.

Before dispatch, PEIS must establish:

- the plan is a recognized, immutable, schema-valid PEIS artifact;
- the plan's evidence, policy, authority, and determinism bindings remain valid;
- the plan's basis stop-state permits progression;
- required human approval has been obtained;
- every requested action resolves to an explicitly registered capability;
- each capability's payload satisfies its contract;
- the execution context is not halted or conflicted.

A successful planning validation is necessary but not sufficient for execution.

### 2.1 Boundary diagram

```text
User objective
     |
     v
PlanningRequest + immutable session snapshot
     |
     v
Local model draft (UNTRUSTED)
     |
     v
PEIS parser / normalizer / validator
     |
     +-------------------------------+
     |                               |
     v                               v
  INVALID                         VALID
     |                               |
     v                               v
Classify / repair /             ValidatedPlanEnvelope
adjudicate once                      |
     |                               v
     +---- revalidate ----------> Execution admission
                                     |
                           +---------+---------+
                           |                   |
                        REJECT              ADMIT
                           |                   |
                           v                   v
                     Failure/HALT         Capability registry
                                               |
                                               v
                                        Capability handler
                                               |
                                               v
                                      ExecutionResultRecord
                                               |
                                               v
                                        Immutable storage
```

No model output may skip either gate.

## 3. Validation input contract

The validator receives an untrusted raw model response and the exact session context under which that response was generated.

Minimum context:

- raw model output;
- normalized PlanningRequest;
- PlanningSessionSnapshot;
- plan schema version;
- action schema version;
- frozen capability inventory snapshot;
- policy snapshot;
- prompt-pack version;
- model identity;
- retrieval context/set ID when retrieval influenced generation;
- determinism envelope.

The validator must not silently substitute current live registry contents for a session-bound capability snapshot.

If a required context binding is missing, invalid, stale, or inconsistent, validation cannot claim success. The applicable structural failure and HALT rules govern the response.

## 4. Canonical plan shape and structural validation

The historical planning draft contract uses a deliberately small JSON shape:

```json
{
  "objective": "string",
  "steps": [
    {
      "action_type": "string"
    }
  ]
}
```

For this planning draft schema:

- top-level keys are restricted to `objective` and `steps`;
- `objective` must be a non-empty string;
- `steps` must be a list;
- each step must be an object;
- each step must contain a non-empty `action_type`;
- unknown top-level and step-level keys are rejected;
- each action type must be present in the bound capability inventory.

The planning draft contract currently requires at least one step. The separate canonical `PlanRecord` model permits an empty step tuple as an explicit no-op/no-further-action plan. These are distinct artifact contracts and must not be conflated. If the planning draft flow is to represent an explicit no-op, that behavior needs a deliberate schema/version decision rather than an undocumented exception.

The canonical executable `PlanRecord` also carries fields not present in the minimal draft shape, including authority, evidence, determinism, decision lineage, stop-state basis, subject, and human authorization.

A validated draft must be converted into the appropriate canonical PEIS plan artifact with all required bindings before it can be admitted for execution.

## 5. Deterministic normalization and repair

The validator may perform only explicitly permitted, semantics-preserving normalization.

The current planning implementation attempts these operations:

- strip surrounding whitespace;
- remove a complete JSON code fence;
- extract the first JSON object from surrounding text;
- parse JSON;
- trim objective and action-type strings.

The historical planning contract allows deterministic structural repair but prohibits changing user intent, inventing capabilities, weakening policy, or silently substituting a different action.

### 5.1 Repair safety

A repair is acceptable only when:

1. the transformation is deterministic;
2. the transformation is within the explicitly permitted repair rules;
3. the user's objective and constraints are preserved;
4. no new capability or action is introduced;
5. the resulting candidate passes the complete validator;
6. the transformation is represented in the validation result/artifact.

The validator must not silently convert an unknown action into a guessed alternative. It must not discard semantically meaningful content merely to obtain a passing schema.

### 5.2 Raw output preservation

The original raw model output must remain available as evidence for the evaluation.

Normalization must not overwrite the raw response. The validation result should distinguish:

- raw output;
- normalized candidate;
- final validated plan, if any;
- errors;
- transformations applied;
- final classification.

This distinction is required for auditability and for later failure/correction examples.

### 5.3 Repair versus adjudication

Deterministic normalization/repair and model adjudication are different operations.

- Deterministic repair is a bounded PEIS transformation governed by explicit rules.
- ChatGPT adjudication is a single bounded repair attempt under Lock 20.
- Neither operation is permitted to bypass final PEIS validation.

## 6. Validation result taxonomy

The historical Planning Control Plane and Planning Review establish four result categories:

| Status | Meaning | Permitted next action |
|---|---|---|
| `VALID` | Candidate passes without repair | Build validated artifact |
| `REPAIRED_VALID` | Permitted deterministic repair occurred and candidate passes | Build validated artifact and preserve repair evidence |
| `ESCALATE_CHATGPT` | Failure is eligible for one bounded adjudication attempt | Build escalation payload and invoke adjudicator once |
| `HARD_FAIL` | Structural, authority, policy, or other non-repairable failure | Stop the affected operation; apply failure/HALT contract |

The current planning validator returns only:

- `VALID`
- `REPAIRED_VALID`
- `INVALID`

The current pipeline treats `INVALID` as escalation-required. That is not equivalent to the four-way historical contract: some invalid conditions must be hard failures and must not be sent to ChatGPT.

### 6.1 Classification must precede escalation

The validator/policy layer must classify the failure before escalation.

The classification policy must distinguish at least:

- syntactic/structural defects eligible for bounded repair;
- unknown or unsupported actions;
- capability legality failures;
- schema-version incompatibility;
- missing required context or bindings;
- evidence/policy/authority mismatch;
- determinism-envelope failure;
- conflict and HALT conditions;
- adjudication-eligible ambiguity versus prohibited scope expansion.

The exact deterministic mapping from each error class to `ESCALATE_CHATGPT` or `HARD_FAIL` requires a dedicated, explicit classification table. The current string-search helper in the pipeline is not sufficient to establish this contract.

### 6.2 Persisted ValidationReport

Validation must produce a structured, persistable ValidationReport, not only a transient procedural dictionary.

Its detailed schema is specified in `PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md`. At minimum it must preserve:

- schema version;
- validation status/classification;
- errors;
- normalized output;
- raw output or immutable raw-output reference;
- PlanningSessionSnapshot reference;
- determinism envelope;
- capability, policy, and plan/action schema versions;
- repair transformations, if any.

A plan cannot be called validated solely because a model or another subsystem says it is valid.

## 7. Adjudication boundary — Lock 20

The adjudicator is a deterministic repair function, not an independent planner or authority.

### 7.1 Input

The adjudicator receives one complete, immutable escalation payload containing the request, original output, validation errors, session snapshot, determinism context, and persisted failure reference where applicable.

It must not:

- fetch external data;
- change the snapshot;
- infer missing context;
- expand the objective;
- introduce capabilities outside the frozen inventory;
- override policy or authority.

### 7.2 Output

The adjudicator returns only the strict plan JSON shape required by the validator.

It must not return explanations, Markdown, comments, extra fields, partial JSON, or free-form natural language.

### 7.3 Single-pass rule

Exactly one adjudication attempt is permitted.

No retry loop, repeated repair cycle, or hidden fallback is allowed.

### 7.4 Mandatory revalidation

Every adjudicated output must pass the same PEIS validation boundary.

- Valid result: continue to canonical artifact construction.
- Invalid result: reject and hard-fail the recovery path.

The adjudicator cannot create a ValidatedPlanEnvelope directly and cannot authorize execution.

## 8. Determinism contract

### 8.1 Meaning of determinism

PEIS determinism does not mean a probabilistic language model is guaranteed to produce identical raw text on every invocation.

It means that PEIS explicitly captures the inputs that affect an evaluation, applies deterministic validation/authority rules, and derives artifact identities from canonical content and the relevant determinism context.

For identical canonical inputs and identical determinism context:

- validation rules must be the same;
- legality decisions must be the same;
- normalization/repair rules must be the same;
- artifact identity must be the same;
- retrieval selection and ordering must be the same where retrieval affects the run.

Different raw model output is different evidence and must be recorded as such.

### 8.2 Lock 14 — global determinism envelope

Lock 14 defines the global envelope for evidence-bound, decision-bearing, promotable, identity-affecting, or reproducibility-critical artifacts.

Its canonical structure captures:

- input fingerprint: content hash, source object IDs, source object versions;
- environment: schema version, policy snapshot, evidence binding;
- processing: extractor binary hash, extractor configuration hash, pipeline version;
- model context: model hash, embedding model version, advisory retrieval-set ID when applicable.

Artifact identity is derived from the normalized envelope, artifact-specific content, and schema version.

### 8.3 Lock 16 — planning/runtime determinism fields

Lock 16 adds the concrete planning/runtime fields:

- schema version;
- evidence binding;
- policy snapshot ID;
- capability inventory snapshot ID;
- prompt-pack version;
- model identity (name, hash, provider);
- execution configuration when model execution occurs;
- retrieval context and parameters when retrieval is used.

The historical Lock 14 and Lock 16 envelopes overlap but are not identical. The Formal Governance Lock Register explicitly preserves that distinction. This document does not silently merge their schemas or claim that the current implementation fully satisfies both. A canonical envelope composition/mapping must be approved and documented.

### 8.4 Identity rules

Before hashing:

- canonicalize object keys;
- order lists deterministically where their semantics permit;
- normalize evidence bindings under Lock 10;
- remove duplicates where required by the applicable contract;
- represent optional/not-applicable fields consistently;
- exclude timestamps and runtime-only diagnostics;
- do not rely on hidden defaults or environment state.

Any output-affecting input change requires a new evaluation and a new artifact identity.

### 8.5 Current implementation mismatch

The current `src/peis/core/determinism.py` defines a frozen `DeterminismEnvelope` with:

- `file_hash`;
- `extractor_binary_hash`;
- `extractor_config_hash`;
- `schema_version`;
- `evidence_snapshot_id`;
- `policy_snapshot_id`;
- optional `model_hash`;
- optional `advisory_retrieval_set_id`.

This implements a useful subset of the global determinism contract. It does not include all Lock 16 planning/runtime fields such as capability snapshot, prompt-pack version, model provider/name, execution configuration, and detailed retrieval parameters.

The planning subsystem separately expects a dictionary-shaped `determinism_envelope` inside its session snapshot. The two representations are not yet shown to be formally reconciled.

Do not invent missing values or claim the full locked envelope is present merely because a partial envelope object exists.

## 9. Validated plan versus executable PlanRecord

These are related but distinct artifact concepts.

### 9.1 ValidatedPlanEnvelope

The planning artifact is the canonical output of the planning validation process. It records the accepted plan, validation result, session snapshot, authority/evidence bindings, and determinism context.

It proves that a candidate passed the planning validation contract for the bound evaluation.

### 9.2 PlanRecord

The repository's `src/peis/plan_record.py` defines a canonical forward-action artifact with:

- plan ID;
- subject ID;
- plan type;
- authority binding;
- evidence binding;
- determinism envelope;
- basis decision ID;
- basis stop-state;
- typed steps;
- summary/rationale/emitter metadata;
- human-authorization state.

Its constructor enforces decision authority, evidence/determinism consistency, stop-state actionability, no HALT progression, and the human gate associated with the basis stop-state.

### 9.3 Conversion/admission boundary

A ValidatedPlanEnvelope must not be treated as a PlanRecord by naming convention or loose dictionary conversion.

A deliberate, validated conversion/admission step must establish:

- the target PlanRecord schema;
- authority and decision lineage;
- evidence and policy bindings;
- determinism consistency;
- allowed action types;
- basis stop-state;
- human authorization requirements;
- immutable identity.

The repository must make this conversion boundary explicit and testable.

## 10. Execution authorization and capability registry

### 10.1 Explicit allow-list

The CapabilityRegistry is the only allowed execution surface.

A capability definition includes:

- canonical `action_type`;
- callable handler;
- whether human authorization is required;
- optional description.

The registry rejects duplicate action registration and unknown action types. There is no dynamic import, fallback execution, or implicit action behavior in the registry contract.

### 10.2 Payload and result shape

A capability receives a mapping-shaped payload and must return a mapping-shaped result. Non-mapping inputs/results are rejected.

Capability handler failures are surfaced as execution errors. They must not be silently converted into success.

### 10.3 Human authorization

A capability marked as requiring human authorization must not execute without explicit authorization.

The current registry-level `execute_capability` enforces the plan-level `human_authorized` boolean passed by the executor.

The current PlanStep also contains `requires_human_authorization`. The inspected executor forwards this value in the payload but does not itself compare the step flag against a separate approval record. The intended relationship between per-capability authorization, per-step authorization, and plan-level human authorization must be made explicit and enforced; a descriptive boolean in a payload is not proof of approval.

### 10.4 Capability snapshot versus live registry

Planning legality must use the frozen capability inventory snapshot bound to the session.

Execution must resolve the authorized action against a controlled registry consistent with the validated plan's capability binding.

The current planning helper reconstructs a default live registry each time it obtains allowed action types. The execution CLI also builds a registry at invocation time. The repository does not yet demonstrate a persisted immutable capability snapshot whose identity is verified across planning and execution.

This is a material determinism and authority gap.

## 11. Stop-state, conflict, and HALT interaction

The shared stop-state algebra includes:

- `RESOLVED`
- `UNKNOWN`
- `UNKNOWN_PENDING`
- `BLOCKED_HUMAN`
- `CONFLICT`
- `HALT_CONFLICT`
- `HALT_STRUCTURAL`

Only states permitted by the shared enforcement rules may progress to execution.

### 11.1 HALT behavior

Locks 13 and 17 govern HALT:

- `HALT_CONFLICT` and `HALT_STRUCTURAL` are hard stop conditions;
- execution and planning progression in the halted evaluation context are prohibited;
- automatic retries, repair loops, fallback recovery, and silent resumption are forbidden;
- read-only inspection and permitted non-authoritative diagnostics may continue;
- a persisted HALT artifact is mandatory;
- exit requires explicit user intervention and a new evaluation context with new bindings and artifact identities.

HALT is not an execution-result status. Stop-state governs admissibility/progression; ExecutionResultRecord describes what happened during an execution that was already admitted.

### 11.2 Conflict

An unresolved conflict blocks execution. It must be represented and resolved through the user-governed conflict process under Lock 18. Neither model nor PEIS may silently choose a winner or merge incompatible outputs.

### 11.3 Human gate

A state requiring human intervention cannot progress until the required explicit approval has been established. A model's assertion that the user approved an action is not sufficient evidence.

## 12. ExecutionResultRecord — historical v1 contract

The implementation conversation contains a detailed design lock for `ExecutionResultRecord`. The following decisions are preserved.

### 12.1 Artifact identity and scope

- Canonical artifact type: `execution_result_record`.
- Schema version: `1.0`.
- One record per full plan execution.
- Deterministic ID format: `execution_result_<hash>`.
- ID derived from canonicalized record content.
- No wall-clock timestamps in the canonical v1 record.
- The executor should return an ExecutionResultRecord object directly; the record is the governed output, not a loose raw dictionary.

### 12.2 Top-level shape

The historical locked fields are:

- `schema_version`;
- `execution_result_record_id`;
- `artifact_type`;
- `authority`;
- `evidence`;
- `determinism`;
- `plan_record_id`;
- `decision_record_id`;
- `subject_id`;
- `execution_status`;
- `step_results`;
- `summary`;
- optional `rationale`;
- optional `emitted_by`.

Do not add `created_at_utc` to the canonical v1 identity-bearing record. If timing is introduced in a later version, it must be explicitly descriptive and excluded from ID derivation under a documented schema/version decision.

### 12.3 Plan-level statuses

Allowed values:

- `SUCCEEDED`
- `PARTIAL`
- `FAILED`
- `SKIPPED`

### 12.4 Step-level statuses

Allowed values:

- `SUCCEEDED`
- `FAILED`
- `SKIPPED`

Do not add `BLOCKED` to the v1 execution result vocabulary. Human gating is performed before execution. A plan that was not authorized must not be represented as an execution that began and then produced a fabricated blocked step.

### 12.5 Step result shape

Each step result contains exactly the v1 contract fields:

- `step_index`;
- `step_id`;
- `action_type`;
- `status`;
- `input_payload`;
- `output_payload`;
- `error`.

The input payload is the normalized mapping actually sent to the capability and is persisted verbatim for auditability.

Capability output remains mapping-only.

For a failed step, `output_payload` is `null`. The structured error contains:

- `error_type`;
- `message`;
- optional `details`.

Raw traceback text is not part of v1.

### 12.6 Partial execution

If a plan contains multiple steps and a step fails:

- persist results for steps that actually ran, including the failed step;
- do not create placeholder records for steps that never ran;
- stop subsequent dispatch according to the execution failure contract;
- set plan-level status to `PARTIAL` if at least one earlier step succeeded before the failure;
- set plan-level status to `FAILED` if the first executed step fails immediately.

A plan that is deliberately skipped before dispatch uses `SKIPPED` only when represented as an actual execution outcome under the applicable execution entry contract. It must not be confused with missing authorization or HALT.

### 12.7 Bindings

ExecutionResultRecord must bind to the same:

- authority context;
- evidence snapshot;
- policy snapshot;
- determinism envelope;
- source PlanRecord;
- basis DecisionRecord;
- subject.

Evidence and policy mismatch with the source plan is a hard failure.

For v1, reuse the exact plan determinism envelope. Do not silently add executor-version or registry-fingerprint fields to the v1 record. Any future expansion requires a deliberate determinism/schema version decision.

### 12.8 Storage

Canonical namespace:

```text
<root>/execution_result_record/<execution_result_record_id>.json
```

The artifact supports audit-grade inspection of what happened. The v1 artifact alone is not required to be sufficient to replay execution without the original plan and runtime context.

## 13. Execution failure and side-effect semantics

Execution is not a planning repair loop.

A capability may have an external side effect. PEIS must not blindly retry a failed handler or assume that a failure means no side effect occurred.

The v1 record captures the outcomes actually observed. If a handler fails:

- record the failed step with a structured error;
- do not fabricate output;
- do not dispatch later steps after the failure under the sequential fail-stop contract;
- preserve already completed step results;
- produce the correct plan-level `PARTIAL` or `FAILED` status;
- do not claim rollback unless the capability contract explicitly guarantees and reports it.

Idempotency, compensation, and retry policy must be capability-specific and explicitly governed. No global automatic retry behavior is implied by the execution-result schema.

## 14. Current repository implementation audit

This is a source-level audit of the current default branch, not a claim that tests were executed as part of this document recovery.

### 14.1 Present

| Area | Repository source | Finding |
|---|---|---|
| Core validation primitives | `src/peis/core/validation.py` | Present |
| Determinism envelope | `src/peis/core/determinism.py` | Present, partial relative to Locks 14/16 |
| Stop-state algebra | `src/peis/core/stop_states.py` | Present |
| Cross-module enforcement | `src/peis/core/enforcement.py` | Present |
| Canonical PlanRecord | `src/peis/plan_record.py` | Present; typed and cross-validated |
| Planning draft validator | `src/peis/planning/validate.py` | Present; three-state taxonomy |
| Capability registry | `src/peis/execution/registry.py` | Present; explicit allow-list and mapping contracts |
| Plan executor | `src/peis/execution/executor.py` | Present; sequential capability dispatch |
| Execution result artifact | `src/peis/execution/result_record.py` | Present; deterministic ID and v1 fields |
| Execution result storage | `src/peis/storage/execution_result_record/store.py` | Present; JSON persistence/load |
| Execution CLI | `src/peis/execution/cli.py` | Present; loads PlanRecord, registers capabilities, executes and persists |

### 14.2 Material gaps

1. **Planning validation uses a live default registry.** `get_allowed_action_types` rebuilds the default registry instead of resolving the immutable capability snapshot ID from the PlanningSessionSnapshot.
2. **Four-way result taxonomy is not implemented.** The planning validator returns `VALID`, `REPAIRED_VALID`, or `INVALID`; the pipeline escalates all invalid results rather than classifying hard failures first.
3. **Planning and execution plan contracts are separate without a demonstrated complete converter.** The minimal draft JSON is not itself a fully bound executable PlanRecord.
4. **Lock 14/16 determinism schemas are not fully reconciled.** The current core dataclass is a partial global envelope and the planning runtime uses a separate dictionary expectation.
5. **Execution registry identity is not bound to a persisted capability snapshot.** The CLI constructs a registry at runtime. The repository does not demonstrate that it matches the snapshot used to validate the plan.
6. **Human approval is represented by a boolean.** The current PlanRecord and executor enforce a boolean gate, but the inspected code does not establish a durable approval artifact or verify a per-step approval record.
7. **Per-step authorization metadata is not independently enforced by the executor.** `PlanStep.requires_human_authorization` is passed to the handler payload, while registry authorization is based on the registered capability's flag and the plan-level `human_authorized` boolean. The intended combination needs an explicit enforcement rule.
8. **Executor return type differs from the historical design lock.** `execute_plan_record` returns `PlanExecutionResult`, while the historical ExecutionResultRecord decision says the executor should return an ExecutionResultRecord object directly. The CLI currently converts the result afterward.
9. **Executor failure handling does not demonstrate partial-result persistence.** The inspected executor raises on a failed capability and returns no partial result object from that path. This conflicts with the locked requirement to record prior successful steps and the failed step, without placeholders for unexecuted steps.
10. **Execution result conversion and persistence are separate from dispatch.** The CLI constructs and persists the result after the executor returns; a thrown execution exception can prevent a complete result artifact from being produced.
11. **Execution result store writes directly to the final file.** It does not visibly use atomic publication or reject a same-ID/different-content collision.
12. **Execution result loading validates fields through the dataclass but does not recompute and verify the stored ID against canonical content.**
13. **Execution CLI does not visibly load an immutable validated-plan artifact by ID.** It loads a PlanRecord JSON file directly. The admission relationship to the planning ValidatedPlanEnvelope is not demonstrated in this entry path.
14. **Stop-state checks exist in PlanRecord construction, but execution entry must also protect against stale authorization/context and a HALT reached after plan creation.** The current executor itself accepts a PlanRecord and registry; no fresh stop-state/HALT service check is visible at that boundary.
15. **The v1 execution result contract has not been demonstrated end-to-end for partial failure, authorization rejection, integrity mismatch, or post-HALT dispatch prevention.**

### 14.3 Correct status statement

The repository does not lack a validator or execution subsystem. It has both.

The accurate assessment is:

> PEIS has a typed PlanRecord with authority/evidence/determinism/stop-state enforcement, a capability allow-list, a planning draft validator, a sequential executor, and a deterministic ExecutionResultRecord model. The complete historical contract is not yet demonstrated because planning validation is not snapshot-bound, validation classification is incomplete, plan admission is not fully integrated, and execution failure/partial-result handling does not meet the locked v1 result behavior.

## 15. Required implementation sequence

Implementation should proceed in dependency order:

1. **Resolve determinism envelope composition.** Reconcile Locks 14 and 16 without silently dropping or inventing fields. Define one explicit planning-to-core mapping/version.
2. **Build immutable CapabilityInventorySnapshot support.** Materialize the registered capability manifest once, persist it, and resolve validation/execution legality from the bound snapshot.
3. **Complete the validation taxonomy.** Implement deterministic classification into `VALID`, `REPAIRED_VALID`, `ESCALATE_CHATGPT`, and `HARD_FAIL`.
4. **Formalize repair rules.** Define exactly which normalizations are permitted, which defects are repairable, and which transformations must be recorded.
5. **Create the structured ValidationReport.** Validate and persist it under its formal schema.
6. **Implement validated-plan admission/conversion.** Convert only a fully validated, correctly bound planning artifact into a canonical PlanRecord.
7. **Strengthen execution authorization.** Verify plan identity, authority/evidence/policy/determinism bindings, stop-state, capability snapshot consistency, and explicit human approval at dispatch time.
8. **Resolve per-step approval semantics.** Define and enforce how capability-level requirements, step-level requirements, and plan-level authorization combine.
9. **Align executor output with ExecutionResultRecord.** Ensure the execution entry point returns the canonical record, or explicitly revise the historical interface decision through a documented versioned decision.
10. **Implement partial-failure recording.** Preserve completed step results and the failed step, omit unexecuted steps, and derive the correct plan-level status.
11. **Make result persistence integrity-safe.** Add atomic writes, immutable collision handling, and ID verification on load.
12. **Add stop/HALT checks at the execution boundary.** Prevent dispatch when the evaluation context is halted or conflicted.
13. **Add deterministic contract tests.** Cover each validation class, repair invariants, envelope changes, capability snapshot drift, plan conversion, authorization, partial failure, and no-dispatch conditions.
14. **Add end-to-end tests.** Exercise draft → validate → adjudicate once if eligible → revalidate → validated plan → execution admission → capability dispatch → ExecutionResultRecord persistence using fake providers and controlled capability handlers.

## 16. Acceptance criteria

The deterministic validation and execution contract is complete only when:

- raw model output is always treated as untrusted;
- every planning result is classified using the four-way taxonomy;
- repair is deterministic, bounded, semantics-preserving, and recorded;
- adjudication occurs only when explicitly eligible and exactly once;
- every adjudicated result is revalidated;
- validation is performed against the immutable capability/policy/schema context bound to the session;
- no validated plan is emitted without complete required bindings;
- no model output is dispatched directly;
- a validated plan is converted to a canonical PlanRecord through a tested admission boundary;
- execution checks current authorization and stop/HALT conditions before dispatch;
- capability handlers are resolved only through the explicit registry;
- capability inputs and outputs obey the mapping contract;
- human authorization is explicit and enforced at the appropriate plan/step/capability scope;
- execution results use the locked timestamp-free v1 identity and status vocabulary;
- one result record captures the full plan execution, including partial failure correctly;
- unexecuted steps do not receive fabricated placeholder results;
- execution results preserve plan, decision, subject, authority, evidence, and determinism bindings;
- stored result IDs and contents are verified on load;
- all failure paths prevent unauthorized progression and preserve auditable outcomes;
- automated tests prove these rules without live model-provider dependencies.

---

## 17. Historical decisions requiring explicit preservation

The following distinctions must remain visible during implementation:

1. Planning draft schema and executable PlanRecord are different contracts.
2. `VALIDATED` is a validation/promotion state, not a new authority class.
3. Lock 14 and Lock 16 define overlapping but distinct determinism requirements.
4. Lock 13 and Lock 17 distinguish HALT semantics and post-HALT mode; neither permits automatic resumption.
5. Execution status is separate from stop-state algebra.
6. ExecutionResultRecord v1 is timestamp-free and plan-execution scoped.
7. A successful validation does not equal user approval or execution authorization.
8. A failed capability invocation does not prove that no external side effect occurred.
9. The historical execution-result interface says the executor returns the canonical record; current code returns an intermediate PlanExecutionResult and converts it later. This mismatch must be consciously resolved, not hidden.
10. Historical implementation chat statements that the subsystem was “complete” are not evidence that the current repository meets every recovered invariant.

---

**End of Deterministic Execution and Validation Contract.**
