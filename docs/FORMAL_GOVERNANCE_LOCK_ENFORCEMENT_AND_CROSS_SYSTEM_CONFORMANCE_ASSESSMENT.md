# PEIS — Formal Governance Lock Enforcement and Cross-System Conformance Assessment

**Document class:** Historical governance reconciliation, source-level enforcement audit, and verification-gap assessment  
**Version:** 1.0  
**Assessment date:** 2026-12-11  
**Status:** Governance decisions recovered in part; core enforcement primitives exist; system-wide enforcement and verification remain incomplete  
**Scope:** Locks 1–20, authority, validation, evidence, retrieval, EEO/hardware boundaries, HALT, determinism, multi-agent operation, conflict resolution, adjudication, execution admission, and test coverage  
**Repository:** `blainesmith33/personal-engineering-intelligence-system`, default branch `main`  
**Related documents:**
- `docs/FORMAL_GOVERNANCE_LOCK_REGISTER.md`
- `docs/DETERMINISTIC_EXECUTION_AND_VALIDATION_CONTRACT.md`
- `docs/MULTI_AGENT_OPERATING_AND_CONFLICT_RESOLUTION_CONTRACT.md`
- `docs/CAPABILITY_INVENTORY_AND_SESSION_SNAPSHOT_GOVERNANCE.md`
- `docs/CAPABILITY_AUTHORITY_REGISTRY_AND_DISPATCH_ENFORCEMENT_ASSESSMENT.md`
- `docs/DETERMINISM_ENVELOPE_IMPLEMENTATION_AND_VERIFICATION_ASSESSMENT.md`
- `docs/RETRIEVAL_DETERMINISM_AND_AUTHORITY_ENFORCEMENT_ASSESSMENT.md`
- `docs/PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md`
- `docs/PLANNING_CONTROL_PLANE_AND_END_TO_END_ORCHESTRATION_ASSESSMENT.md`
- `docs/VERSIONING_AUTHORITY_AND_IMMUTABLE_ARTIFACT_LIFECYCLE.md`

**Historical sources inspected:**
- `extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md` — recovered Lock 8–14 source text and references to earlier locks.
- `extracted_chats/PEIS Planning Review_69ce7d11-082c-83e8-9523-b2bf00c68cb2.md` — Lock 15–18, Lock 20, and post-HALT/multi-agent governance.
- `extracted_chats/PEIS Environment Design_69c9e242-3c84-83e8-892b-6d71f5fdb7b9.md` — capability registry, startup inventory, and session-bound capability design.
- `extracted_chats/Orchestrator for Multi-Agent Interaction_69cecc12-d290-83e8-b2fb-c33bdd7e739f.md` — gateway/orchestration boundary and user stop requirements.
- `extracted_chats/PEIS Conversation Layer_69ceb26c-5fdc-83e8-b08a-9496fef66981.md` — Open WebUI conversation layer and routing responsibilities.
- `extracted_chats/PEIS - IMP_69c96f01-a78c-83e8-8dc6-56418406f6f4.md`
- `extracted_chats/PEIS - IMP cont a_69c9a38e-4114-83e8-87f4-5f888dce02a6.md`

---

## 1. Executive assessment

PEIS has a substantial, explicit governance design. The recovered decisions define authority boundaries, validation, evidence binding, retrieval failure behavior, execution-environment boundaries, HALT, determinism, multi-agent roles, conflict resolution, and the adjudicator interface.

The source tree also contains real enforcement primitives:
- typed authority bindings and checks;
- evidence/policy binding checks;
- a shared stop-state algebra;
- cross-module enforcement functions;
- a frozen determinism value object;
- typed DecisionRecord, EvaluationRecord, and PlanRecord models;
- a capability allow-list and controlled executor;
- tests for several of these core primitives.

These are meaningful foundations. They are not evidence that every lock is implemented end-to-end.

### 1.1 Principal conclusion

**PEIS currently enforces selected governance invariants at typed-object and function boundaries, but it does not yet demonstrate system-wide governance enforcement across the complete request → planning → validation → artifact → admission → execution lifecycle.**

The most important distinction is between a rule that a dataclass can check when constructed and a governance service that guarantees the rule is applied to every relevant operation.

For example:
- `PlanRecord` rejects advisory authority and HALT stop states when it is constructed.
- `CapabilityRegistry` rejects unknown actions and enforces its capability-level authorization flag.
- `StopState` defines terminal and HALT states.
- `enforce_decision_contract` checks authority, evidence, policy, and determinism agreement.

But the inspected repository does not demonstrate:
- a system-wide persisted HALT mode that every planning and execution entry point consults;
- a persisted, verifiable user approval record rather than a boolean;
- a complete Lock 10 primary-plus-supplemental evidence binding;
- a complete Lock 14/16 determinism envelope;
- Lock 11 authority-aware retrieval routing and failure artifacts;
- Lock 18 conflict detection, conflict artifacts, and user-only resolution;
- Lock 8/9 GA promotion and persisted VALIDATED transition artifacts;
- Lock 12 EEO-versus-hardware classification and approval workflow;
- universal gateway enforcement that routes all planning through the canonical control plane.

### 1.2 Governance status must not be weakened to match code

The recovered lock register is explicit:
- Locks 8–18 and Lock 20 have finalization evidence in the available exports.
- Lock 19 is proposed, not proven finalized.
- Locks 1–7 are incomplete in the recovered source corpus. Some are referenced, but their original complete text is unavailable.

This document preserves those statuses. It does not invent missing lock text, promote Lock 19, or merge overlapping locks without authority.

### 1.3 Audit method and limits

This assessment compares:
1. historical lock text in the extracted conversation exports;
2. the recovered governance register and existing technical contracts;
3. current source modules and test module inventory.

This was a static source/documentation inspection. No tests were run, no provider calls were made, no deployment was exercised, and no source code was changed. A source-level finding that a check exists does not prove all call paths invoke it. A missing source module in the inspected tree is reported as “not demonstrated in the inspected repository,” not as a claim about every possible external deployment component.

## 2. Governance lock recovery and authority status

### 2.1 Recovered lock register

| Lock | Recovered subject | Historical status | Audit treatment |
|---:|---|---|---|
| 1 | Not recovered | Unknown; source recovery required | Do not infer requirements |
| 2 | Referenced as VALIDATED-state/query-routing decision | Referenced as locked; full source unavailable | Preserve reference; recover original |
| 3 | Not recovered | Unknown; source recovery required | Do not infer requirements |
| 4 | Hardware Boundary | Referenced as locked; full source unavailable | Lock 12 elaborates boundary but does not replace original |
| 5 | Evidence snapshot granularity/evidence doctrine | Referenced as locked; full source unavailable | Lock 10 supplies a recovered evidence-binding structure; do not assume it is the complete original Lock 5 |
| 6 | Relationship Object Creation Authority | Referenced as locked; full source unavailable | Do not infer complete creation rules |
| 7 | Stop-state algebra enforcement | Referenced as existing; full source unavailable | Current stop-state code is evidence of a shared algebra, not proof of the complete original Lock 7 |
| 8 | Identity Authority Boundary | Finalized and binding | Promotion path not demonstrated in current source |
| 9 | Validated Artifact Schema | Finalized and binding | GA promotion validation artifact not demonstrated |
| 10 | Evidence Binding Structure | Finalized and binding | Current evidence model is narrower than locked shape |
| 11 | Retrieval Failure Behavior | Finalized and binding | Current planning retrieval does not enforce the required routing outcomes |
| 12 | EEO vs Hardware/Platform Boundary | Finalized and binding | No end-to-end classifier/approval workflow demonstrated |
| 13 | HALT Behavior / Post-Failure State | Finalized and binding | Stop-state primitives exist; durable system-wide HALT mode incomplete |
| 14 | Global Determinism Envelope | Finalized and binding | Core value object implements a subset |
| 15 | Multi-Agent Operating Contract | Finalized and binding | Role and turn rules documented; runtime enforcement incomplete |
| 16 | Concrete Planning/Runtime Determinism Envelope | Finalized and binding | Full typed envelope and binding lifecycle incomplete |
| 17 | Post-HALT System Mode | Finalized and binding | No global persisted HALT-mode gate demonstrated |
| 18 | Multi-Agent Conflict Resolution | Finalized and binding | Conflict service/artifact/user-resolution path not demonstrated |
| 19 | Artifact Store Location | Proposed; finalization not evidenced | Do not call this a binding lock |
| 20 | Adjudicator Interface | Finalized/locked | One-pass recovery code exists; complete input/lineage enforcement incomplete |

### 2.2 Lock provenance rules

The original conversation exports remain the historical source of each lock. The register is a recovery index, not permission to reconstruct missing decisions from assumptions.

The following distinctions are mandatory:
- A referenced lock is not the same as recovered full lock text.
- A proposal that influenced code is not automatically a finalized lock.
- An implementation convention is not a governance decision.
- A later technical document may assess a lock but cannot silently amend it.
- Overlapping locks remain separate until their relationship is explicitly reconciled.

### 2.3 Known lock overlaps that remain unresolved

**Lock 13 and Lock 17 — HALT:** Lock 13 defines HALT types, prohibited authoritative operations, restricted non-authoritative continuation, HALT artifact requirements, and resumption conditions. Lock 17 defines the post-HALT operating mode, read-only permissions, disabled planning/execution, explicit user intervention, and new evaluation context. Preserve both; do not treat the enum alone as the complete implementation.

**Lock 14 and Lock 16 — determinism:** Lock 14 defines global input/source, environment, processing, and model-context fields. Lock 16 defines concrete planning/runtime fields including capability snapshot, prompt pack, model identity, actual execution configuration, and retrieval context. The canonical composition remains unresolved. The smaller core dataclass does not satisfy both.

**Lock 15 and Lock 18 — multi-agent conflict:** Lock 15 defines roles, turn order, stop, turn budgets, and user arbitration. Lock 18 formalizes conflict categories, detection, conflict artifacts, and user-only resolution. Lock 18 elaborates rather than replaces Lock 15.

## 3. Enforcement architecture: what exists in code

### 3.1 Authority primitives — `src/peis/core/authority.py`

The module defines:
- `AuthorityClass.AUTHORITATIVE`;
- `DERIVED_AUTHORITATIVE`;
- `ADVISORY`;
- `DESCRIPTIVE`;
- `EvidenceRole`;
- immutable `AuthorityBinding`;
- constructors for authoritative, derived-authoritative, advisory, and descriptive bindings;
- `assert_decision_authority`;
- `assert_non_authoritative`;
- `choose_more_authoritative`;
- guards against advisory/descriptive inputs in decision logic.

**What is genuinely enforced:** typed authority classification and rejection of non-authoritative bindings at call sites that invoke these checks. Authoritative bindings require evidence and policy snapshot IDs.

**What this does not implement:** the historical GA0/GA6/GA7 identity lifecycle, a promotion service, a persisted VALIDATED transition artifact, or a global proof that every decision path checks authority. The code's authority enum is not a substitute for the historical identity-class model.

### 3.2 Evidence primitives — `src/peis/core/evidence.py`

The module defines immutable `EvidenceSnapshotRef`, `PolicySnapshotRef`, and `EvidenceBinding`, plus checks for:
- required evidence binding;
- exact binding equality;
- absence of mixed bindings within an input set.

**Material Lock 10 gap:** the current `EvidenceBinding` carries one `evidence_snapshot_id` and one `policy_snapshot_id`. It does not model exactly one `primary_snapshot_id` plus an ordered list of `supplemental_snapshot_ids`. Therefore it cannot express, normalize, hash, or validate the complete locked evidence structure.

The module enforces a useful single-evidence/single-policy pair, but this is not the full Lock 10 contract.

### 3.3 Determinism primitive — `src/peis/core/determinism.py`

The frozen `DeterminismEnvelope` currently contains:
- `file_hash`;
- `extractor_binary_hash`;
- `extractor_config_hash`;
- `schema_version`;
- `evidence_snapshot_id`;
- `policy_snapshot_id`;
- optional `model_hash`;
- optional `advisory_retrieval_set_id`.

It supports serialization, equality, field diffs, mixed-envelope rejection, and `requires_new_artifact`.

**Material Lock 14/16 gap:** this value object does not contain the complete source object IDs/versions, structured Lock 10 evidence binding, processing pipeline version, embedding model version, capability snapshot ID, prompt-pack version, provider/model name, actual execution configuration, or structured retrieval-set/top-k context required by the recovered locks.

A separate PlanningSessionSnapshot records several planning-context labels, but a snapshot is not automatically a determinism envelope. Their composition and verification remain unresolved.

### 3.4 Cross-module enforcement — `src/peis/core/enforcement.py`

This module provides real checks for:
- decision authority;
- shared stop-state validity;
- matching decision/evidence/policy IDs;
- matching determinism/evidence/policy IDs;
- non-empty input sets;
- identical evidence bindings and determinism envelopes;
- HALT rejection;
- progress only from `RESOLVED`;
- human intervention requirement based on stop state.

This is one of PEIS's strongest foundations: it makes cross-module invariants explicit rather than leaving every record constructor to invent its own checks.

**Boundary limitation:** these are callable enforcement functions. The audit must still establish that every route, service, artifact writer, promotion path, and dispatcher invokes the correct function. Presence in this module does not make the checks global automatically.

### 3.5 Stop-state algebra — `src/peis/core/stop_states.py`

The shared enum contains:
- `RESOLVED`;
- `UNKNOWN`;
- `UNKNOWN_PENDING`;
- `BLOCKED_HUMAN`;
- `CONFLICT`;
- `HALT_CONFLICT`;
- `HALT_STRUCTURAL`.

It provides terminal/HALT classification, progress eligibility, human-intervention detection, severity ordering, and immutable `StopDecision` with evidence/policy IDs.

**What is enforced:** invalid custom states are rejected by the shared parser/checks; `can_progress` returns true only for `RESOLVED`; HALT states cannot be marked resumable in the same StopDecision.

**What is not demonstrated:** a persisted global state machine that every subsystem consults, a HALT record writer and resolver, automatic blocking of all API entry points during HALT MODE, or an explicit new-evaluation recovery service.

### 3.6 Typed records and internal runtime

`DecisionRecord`, `EvaluationRecord`, and `PlanRecord` apply the shared authority/evidence/determinism/stop-state contracts at construction boundaries.

`PlanRecord` specifically:
- requires a decision-authoritative binding;
- requires evidence and determinism objects;
- checks evidence/policy agreement between the evidence binding and determinism envelope;
- rejects HALT progression;
- applies stop-state actionability and human-gate checks.

This is genuine local enforcement. It is not a complete planning-to-execution admission service. A typed PlanRecord is not itself proof that a corresponding VALIDATED artifact exists, that its source version is current, or that its session capability snapshot is still compatible.

## 4. Execution boundary and authorization audit

### 4.1 Explicit allow-list — `src/peis/execution/registry.py`

The current `CapabilityRegistry`:
- registers explicit `Capability` objects;
- rejects duplicate action types;
- rejects unknown actions;
- returns action types in sorted order;
- does not use dynamic imports or fallback execution;
- validates mapping-shaped payloads and results;
- surfaces handler failures;
- enforces `Capability.requires_human_authorization` against the `human_authorized` boolean supplied to `execute_capability`.

This is a valid controlled-dispatch foundation.

### 4.2 Plan executor — `src/peis/execution/executor.py`

`execute_plan_record` requires a `CapabilityRegistry` and a typed `PlanRecord`, then dispatches each step through `execute_capability`. Handler failures are surfaced as execution errors.

**Important authorization gap:** `PlanStep` has its own `requires_human_authorization` field. The executor includes that field in the handler payload but does not independently compare it against a distinct approval record. The registry checks the capability-level requirement against the plan-level `human_authorized` boolean. A descriptive step boolean in the payload is not proof that the required user approval occurred.

**Required correction:** define the relationship among capability-level authorization, step-level authorization, plan-level authorization, and a durable approval artifact. Execution must verify the approval's identity, scope, plan/step binding, and applicable policy before dispatch. Do not treat a mutable or caller-supplied boolean as sufficient approval evidence.

### 4.3 Capability snapshot is not bound to dispatch

The live registry is explicit, but the repository does not demonstrate a persisted immutable CapabilityInventorySnapshot that is resolved and checked against the plan's session binding at execution time.

The execution CLI builds a registry at invocation time. The current executor accepts that registry and the PlanRecord; it does not itself resolve a capability snapshot identity or verify compatibility between the capability implementation and the snapshot under which the plan was validated.

The detailed capability assessment also identifies a defect in `src/peis/planning/contracts.py`: it calls `_register_default_capabilities(registry)` without the required keyword-only `repo_root` argument. The helper therefore cannot construct the intended registry as written. The same assessment identifies a fail-open pattern where an empty allowed-action set can bypass membership enforcement.

### 4.4 PlanRecord admission is not full execution authorization

The PlanRecord constructor blocks non-authoritative plans and HALT states, but it does not establish:
- a persisted VALIDATED transition artifact;
- the exact validated source version;
- a verified capability snapshot;
- a current policy/authority compatibility check;
- a durable approval record;
- global HALT MODE status;
- conflict-free status backed by a conflict-resolution artifact.

The execution boundary is therefore partially enforced, not fully governed.

## 5. Lock-by-lock enforcement findings

### Lock 8 — Identity Authority Boundary

**Binding requirement:** identity reaches GA0 only through explicit promotion from GA7/GA6 via a persisted VALIDATED artifact. Promotion must check conflict resolution, authority, evidence, schema, and determinism. Direct GA0 creation by ingestion, retrieval, inference, or writer output is prohibited.

**Repository evidence:** generic AuthorityBinding classes and typed record enforcement exist.

**Gap:** the inspected source tree does not demonstrate the GA0/GA6/GA7 identity model, an identity promotion engine, or a service that rejects all alternate GA0 creation paths. The generic authority classes do not encode this promotion lifecycle.

**Status:** governance recovered; generic authority primitives present; identity-promotion enforcement not demonstrated.

### Lock 9 — Validated Artifact Schema

**Binding requirement:** VALIDATED is a persisted transition proof, not an authority class. It must bind source ID/version, source and target authority classes, explicit checks, primary/supplemental evidence, policy, validator identity, conflict result/references, schema version, and result status. Promotion requires a VALID artifact matching the exact source version and target class.

**Repository evidence:** planning has validated-plan artifacts and validation results; typed records exist.

**Gap:** the planning ValidatedPlanEnvelope is not the same as the historical GA promotion VALIDATED artifact. The inspected tree does not demonstrate the complete Lock 9 schema, transition-artifact store, or promotion dependency check.

**Status:** planning validation artifacts partially present; Lock 9 promotion proof/enforcement not demonstrated.

### Lock 10 — Evidence Binding Structure

**Binding requirement:** exactly one primary evidence snapshot plus zero or more ordered supplemental snapshots; canonical ordering, duplicate removal, primary exclusion from supplemental, and inclusion of the ordered binding in identity.

**Repository evidence:** `EvidenceBinding` requires one evidence snapshot ID and one policy snapshot ID. It enforces equality and rejects mixed bindings.

**Gap:** the primary/supplemental structure and its ordering/normalization are not represented in the current core value object.

**Status:** partial single-snapshot binding; full Lock 10 not implemented in the inspected core model.

### Lock 11 — Retrieval Failure Behavior

**Binding requirement:** authoritative/decision-bearing flows HARD_FAIL when required sources/surfaces are disallowed or unavailable, and persist a retrieval-failure artifact. Supporting/exploratory flows may return a restricted response using allowed sources only, with explicit incompleteness.

**Repository evidence:** planning retrieval selects examples; related docs define authority-aware retrieval.

**Gap:** the inspected `PlanningRetrieval` does not classify operation authority, evaluate source/surface allow/deny policy, implement the hard-fail/restricted-response split, or emit the required retrieval-failure artifact. Eligibility-before-ranking and manifest-backed retrieval are also missing.

**Status:** documented and binding; retrieval selection exists; Lock 11 routing enforcement not demonstrated.

### Lock 12 — EEO vs Hardware/Platform Boundary

**Binding requirement:** classify actions by actual scope and persistence. Workload-scoped reversible settings are EEO; persistent host/OS/hardware/driver/firmware changes are hardware/platform actions. EEO cannot mutate host state. Hardware changes are recommendation-first and approval-gated, never automatically executed.

**Repository evidence:** Lock 12 is documented in the register and technical material.

**Gap:** the inspected source tree does not demonstrate a dedicated EEO decision model, hardware/platform classification service, approval workflow, or dispatch guard that enforces the boundary. No EEO-specific test module was found in the inspected test directory.

**Status:** binding historical rule recovered; implementation enforcement not demonstrated.

### Lock 13 — HALT Behavior / Post-Failure State

**Binding requirement:** HALT_CONFLICT and HALT_STRUCTURAL stop authoritative and decision-bearing work. HALT artifacts are mandatory. During HALT, authoritative mutation/promotion/execution is prohibited; explicitly non-authoritative read-only work may continue. Recovery requires root-cause resolution, new evidence, and a new evaluation context.

**Repository evidence:** StopState includes both HALT values; StopDecision rejects resumable HALT; enforcement functions and PlanRecord reject HALT progression.

**Gap:** no global HALT controller/state resolver or persisted HALT artifact service is demonstrated. No proof that gateway/planning/execution entry points consult a durable HALT state before work. No recovery service enforcing a new evidence snapshot and new determinism context is demonstrated.

**Status:** state primitives and local PlanRecord gate present; system-wide HALT lifecycle incomplete.

### Lock 14 — Global Determinism Envelope

**Binding requirement:** all output-affecting inputs are captured; any changed input requires a new artifact. Envelope covers input/source fingerprints, environment, processing, and model context; canonical identity excludes timestamps/random/runtime ordering.

**Repository evidence:** frozen DeterminismEnvelope, equality/diff/new-artifact helper, and canonical JSON hashing in selected stores.

**Gap:** the core envelope is a subset of the locked fields. Source object IDs/versions, structured evidence binding, pipeline version, and embedding model version are absent. Canonicalization and persistence verification are not end-to-end.

**Status:** useful partial primitive; full Lock 14 not implemented.

### Lock 15 — Multi-Agent Operating Contract

**Binding requirement:** user final authority; Local AI retrieval/advisory only; ChatGPT reasoning/adjudication only; PEIS enforces validation/capability/artifact/determinism/stop-state/execution. Default turn cycle is bounded; stop halts interaction immediately; unresolved disagreement requires user arbitration; no artifact without validation, snapshot binding, and determinism.

**Repository evidence:** ConversationEngine and gateway orchestrator exist; gateway config has turn-budget settings; role contracts are documented.

**Gap:** the gateway route does not demonstrate a single end-to-end Lock 15 controller. ConversationEngine's fixed four-call sequence is separate from the planning escalation path and, as documented in the prior planning assessment, its final ChatGPT draft is not consumed by the subsequent planning draft generator. The user stop flag is checked only at the start of ConversationEngine; cancellation during a provider call or between later calls is not shown as a durable, propagated stop. The gateway does not connect the complete multi-agent conflict and user arbitration path.

**Important distinction:** the planning-specific Lock 20 path allows one ChatGPT adjudication attempt only after PEIS classifies an eligible failure. That exception path must not be confused with the general Lock 15 multi-agent cycle. Operation policy must choose the correct governed path.

**Status:** role/turn contracts documented and partial orchestration exists; user-stop, role, and artifact-boundary enforcement is incomplete end-to-end.

### Lock 16 — Concrete Planning/Runtime Determinism Envelope

**Binding requirement:** schema version, Lock 10 evidence binding, policy snapshot, capability snapshot, prompt-pack version, model name/hash/provider, actual execution configuration when model execution occurs, and retrieval-set/embedding/top-k context when retrieval influences output. Missing required bindings or unknown actual execution configuration fail closed.

**Repository evidence:** PlanningSessionSnapshot records several planning environment identifiers; core DeterminismEnvelope captures a smaller set.

**Gap:** neither structure alone implements Lock 16. The current core envelope omits most Lock 16 fields; the snapshot builder does not prove that referenced artifacts/manifests resolve and match. The two representations have not been formally composed or validated as one evaluation context.

**Status:** partial planning snapshot and partial determinism object; complete Lock 16 enforcement not demonstrated.

### Lock 17 — Post-HALT System Mode

**Binding requirement:** HALT is terminal and non-resumable within the current evaluation. Planning and execution are disabled; automatic retry/repair/fallback is forbidden; read-only inspection is allowed; exit requires explicit user action and a new evaluation context.

**Repository evidence:** stop-state helpers and PlanRecord constructor reject HALT plans; `can_progress` allows only RESOLVED.

**Gap:** no persisted HALT MODE gate across API, planning, retrieval, artifact mutation, and execution is demonstrated. The enum alone cannot prevent another entry point from starting work in a halted session. No mandatory HALT artifact and new-context recovery service is shown.

**Status:** local state algebra exists; global post-HALT mode not implemented end-to-end.

### Lock 18 — Multi-Agent Conflict Resolution

**Binding requirement:** detect structural, semantic, authority, validation, and retrieval conflicts; persist a conflict artifact; set CONFLICT; block execution; resolve only through user arbitration; create a new evaluation context after resolution.

**Repository evidence:** StopState includes CONFLICT; multi-agent design is documented; ConversationEngine coordinates providers.

**Gap:** no conflict record type/schema/store, comparison service, conflict detector, conflict-to-stop-state transition, user-resolution record, or new-context recovery path is demonstrated in the inspected source tree. Conversation sequencing is not conflict detection. No conflict-specific test module exists.

**Status:** binding contract recovered; conflict lifecycle implementation not demonstrated.

### Lock 19 — Artifact Store Location

**Historical status:** proposed, not proven finalized.

**Repository evidence:** planning artifact store accepts a caller-supplied base path; planning lifecycle documentation discusses `data/planning_artifacts/`.

**Gap:** do not present the proposed directory as a binding governance decision until finalization is recovered or explicitly reconfirmed. The storage implementation should still satisfy the separately documented persistence requirements, but this audit does not promote the proposed path to a lock.

**Status:** proposal only; no governance promotion made.

### Lock 20 — Adjudicator Interface

**Binding requirement:** complete immutable escalation payload; no external data fetch, snapshot mutation, or missing-context inference; strict plan JSON only; one attempt; mandatory PEIS revalidation; no new capabilities or policy override.

**Repository evidence:** `adjudicate_escalation` provides a callable boundary; `recover.py` makes one adjudicator call and revalidates output.

**Gap:** the planning pipeline currently classifies every INVALID as escalation-required rather than distinguishing HARD_FAIL. The persisted failure ID is discarded and recovery passes `failure_case_id=None`. The complete immutable payload and its referenced artifacts are not verified at the boundary. The real gateway route does not invoke the canonical planning recovery path. No planning-specific tests prove the complete Lock 20 behavior.

**Status:** one-pass call/revalidation skeleton present; complete Lock 20 enforcement not demonstrated.

## 6. Cross-lock enforcement matrix

| Governance domain | Relevant locks | Core primitive | End-to-end enforcement finding |
|---|---|---|---|
| Identity authority and promotion | 8, 9 | Generic AuthorityBinding | GA promotion lifecycle and VALIDATED proof missing |
| Evidence integrity | 9, 10 | EvidenceBinding, equality checks | Primary/supplemental structure absent |
| Retrieval authority | 11, 14, 16 | PlanningRetrieval | Hard-fail/restricted routing and failure artifact absent |
| EEO/hardware separation | 12, 16 | No dedicated service found | Classifier and approval gate not demonstrated |
| HALT and stop-state | 7, 13, 17 | StopState, StopDecision, enforcement | Global persisted HALT mode and recovery incomplete |
| Determinism | 14, 16 | DeterminismEnvelope | Partial fields; envelope/snapshot not reconciled |
| Agent roles and stop | 15 | ConversationEngine/gateway | User stop/cancel and path selection incomplete |
| Conflict/user arbitration | 15, 18 | CONFLICT enum | Conflict detection/artifact/user resolution absent |
| Adjudication | 20 | recover.py/adjudicate.py | One-pass skeleton; eligibility and lineage gaps |
| Execution authorization | 8, 9, 12, 13, 15, 17 | Registry, PlanRecord, executor | Boolean approval and snapshot compatibility gaps |
| Artifact immutability | 9, 10, 14, 16, proposed 19 | Stores and hashing helpers | Planning store integrity/atomicity/schema gaps |

## 7. Test coverage: what is actually tested

The inspected `src/peis/tests` directory contains 22 test modules. Relevant governance tests include:

| Test module | Existing focus | What it does not establish |
|---|---|---|
| `test_core_authority.py` | Authoritative accepted; advisory rejected | Global path coverage; GA promotion |
| `test_core_evidence.py` | Same binding passes; mismatch fails | Lock 10 primary/supplemental normalization |
| `test_core_enforcement.py` | Authority, mixed binding, progress, HALT, human gate | Every service/API path invokes enforcement |
| `test_core_stop_states.py` | State properties and basic progress/HALT classification | Persisted HALT MODE and recovery lifecycle |
| `test_core_determinism.py` | Same envelope and changed file hash behavior | Complete Lock 14/16 fields, canonical artifact persistence, replay |
| `test_execution_registry.py` | Explicit registration, unknown action, capability-level human gate, handler errors | Durable approval records and snapshot compatibility |
| `test_execution_executor.py` | Typed PlanRecord dispatch, unknown action, execution failure, capability authorization | Step-level approval evidence and global HALT/conflict checks |
| `test_plan_record.py` | Authority, evidence/determinism match, HALT, human-gated stop state | VALIDATED artifact and full admission boundary |

The test inventory contains no dedicated modules for:
- Lock 8 GA identity promotion;
- Lock 9 VALIDATED transition artifacts;
- Lock 10 supplemental evidence;
- Lock 11 retrieval routing/failure artifacts;
- Lock 12 EEO/hardware classification and approval;
- persisted HALT artifact and HALT MODE;
- Lock 15 stop/cancel behavior across provider calls;
- Lock 18 conflict detection, persistence, and user arbitration;
- Lock 20 planning escalation and single-pass behavior;
- end-to-end enforcement through the FastAPI gateway.

The two current determinism tests establish only a narrow object-comparison behavior. They do not demonstrate deterministic evaluation replay.

**Test status:** source test files were inspected, not executed. No pass/fail result is claimed.

## 8. Material implementation risks

### 8.1 Local enforcement can be bypassed by another entry point

Typed constructors and helper functions are useful only if all relevant entry points route through them. The gateway, legacy orchestration path, planning runtime, internal pipeline, and CLI are not yet shown to share a single enforcement boundary.

### 8.2 Boolean authorization is not an approval record

The `human_authorized` boolean can be supplied to a PlanRecord and passed to the registry. The repository does not demonstrate who approved what, when, under which policy, for which plan/step, or whether the approval is still valid. The model must never be able to assert user approval on the user's behalf.

### 8.3 Stop-state value is not persisted system state

A StopDecision can represent a state, and PlanRecord can reject HALT. But a system-wide HALT MODE requires a durable state/artifact and a mandatory gate at every planning, mutation, dispatch, and API entry point.

### 8.4 Governance documents do not enforce themselves

Prompt instructions, README claims, schema examples, and architecture diagrams cannot replace code-level checks. In particular, an LLM prompt cannot enforce action authority, source eligibility, user approval, conflict resolution, or immutable persistence.

### 8.5 Incomplete historical recovery is a real governance dependency

Locks 1–7 must not be silently reconstructed from current code or summaries. Lock 19 must not be silently promoted. These are source/authority questions, not implementation details.

## 9. Required remediation sequence

The following is the recommended dependency order. It does not authorize creating parallel governance systems or changing the historical lock text.

### Stage 1 — Close governance provenance first

1. Recover the original full source conversations/exports for Locks 1–7.
2. Establish whether Lock 19 was ever formally finalized; if not, retain proposal status until the user explicitly decides.
3. Create a lock-to-requirement traceability index with exact source passages and current implementation/test references.
4. Record unresolved overlaps without merging them: 13/17, 14/16, and 15/18.

### Stage 2 — Complete canonical authority and evidence models

5. Define the GA identity-class model and explicit promotion service for Lock 8.
6. Implement the exact Lock 9 VALIDATED transition artifact schema, immutable persistence, and promotion checks.
7. Extend EvidenceBinding to the exact Lock 10 primary-plus-ordered-supplemental shape.
8. Ensure all evidence-bound records use the same canonical evidence contract.

### Stage 3 — Complete deterministic session governance

9. Approve the explicit Lock 14/16 envelope composition and version it.
10. Implement typed global and planning/runtime envelope models with applicability rules.
11. Resolve and integrity-check capability, policy, schema, prompt-pack, model, execution-config, and retrieval references before provider calls.
12. Make artifact identity and read-time verification consistent with canonical serialization.

### Stage 4 — Enforce retrieval and EEO boundaries

13. Implement Lock 11 operation classification before retrieval.
14. Implement hard-fail and restricted-response branches with the required persisted failure artifact.
15. Implement eligibility-before-ranking, source provenance, and retrieval-set identity.
16. Implement Lock 12 EEO/hardware classification by actual scope/persistence.
17. Require explicit human approval before host/hardware/platform actions; never dispatch those actions automatically.

### Stage 5 — Make HALT and conflict real system services

18. Implement a persisted HALT record and global HALT MODE gate.
19. Require every gateway, planning, artifact mutation, and execution entry point to consult the current evaluation's stop state.
20. Implement new-context recovery with new evidence, determinism, and artifact IDs.
21. Implement Lock 18 conflict comparison, typed conflict artifacts, CONFLICT stop transition, and user-only resolution.
22. Ensure conflict resolution creates a new evaluation context and never mutates the prior conflict record.

### Stage 6 — Complete multi-agent and adjudicator controls

23. Make Lock 15 operation selection, roles, and turn budgets explicit and enforceable.
24. Propagate user stop/cancellation between all provider calls and prevent any subsequent call after stop.
25. Keep general multi-agent interaction distinct from planning-specific Lock 20 escalation.
26. Implement four-way validation classification before adjudication.
27. Persist failure IDs and carry them into the immutable escalation payload and correction artifact.
28. Prove exactly one adjudicator call, strict output, and mandatory revalidation; HARD_FAIL must never be escalated.

### Stage 7 — Close execution authorization

29. Define durable approval artifacts and bind approvals to plan/step/capability/policy.
30. Enforce both capability-level and step-level authorization against those approval artifacts.
31. Verify that the executing registry is compatible with the capability snapshot used to validate the plan.
32. Establish the validated-plan-to-PlanRecord admission contract.
33. Require current stop-state, conflict, policy, evidence, and authority checks immediately before dispatch.

### Stage 8 — Prove governance end-to-end

34. Add tests that deliberately bypass or omit each required binding and assert fail-closed behavior.
35. Test every lock's negative path, not only the successful constructor/helper path.
36. Test all public entry points, including API, CLI, planning runtime, and internal pipeline.
37. Test HALT and cancellation between provider calls and immediately before dispatch.
38. Test same-ID/different-content collisions, immutable artifact writes, and read-time integrity verification.
39. Test that a lower-authority retrieved example cannot change capabilities, policy, or authority.
40. Test user arbitration and new-context recovery without mutation of prior artifacts.
41. Run the complete suite and record exact command, environment, commit, and result before declaring enforcement complete.

## 10. Acceptance criteria for governance conformance

PEIS must not be described as governance-complete until all of the following are true:

- Every recovered binding lock is traceable to its historical source and an explicit implementation owner.
- Locks 1–7 have been recovered or are explicitly recorded as unresolved with no invented semantics.
- Lock 19's status remains accurately represented.
- Identity promotion cannot bypass the Lock 9 VALIDATED proof.
- Every evidence-bound artifact carries the complete Lock 10 evidence binding.
- Every authoritative retrieval flow follows Lock 11 hard-fail behavior.
- Every permitted restricted response declares incompleteness and non-authoritative scope.
- EEO cannot mutate host state; hardware/platform changes are approval-gated.
- HALT produces a persisted artifact and disables prohibited operations across every entry point.
- HALT recovery requires explicit user intervention and a new evaluation context.
- Lock 14/16 fields are represented and bound without silently collapsing their semantics.
- All model/provider turns obey Lock 15 roles, budgets, and stop behavior.
- Unresolved conflicts produce immutable conflict artifacts and require user arbitration.
- Lock 20 adjudication is one-pass, eligible-only, strict-output, and revalidated.
- Execution requires a valid admitted plan, current compatible capability implementation, current stop-state, and durable scoped approval where required.
- Tests demonstrate both permitted behavior and fail-closed behavior at all relevant service/API/CLI boundaries.

## 11. Final conclusion

PEIS does not lack governance design. It has a strong set of recovered rules and a meaningful core enforcement layer. The source code already demonstrates real work: typed authority bindings, evidence/policy consistency checks, stop-state algebra, determinism comparison, explicit capability registration, and guarded PlanRecord/executor behavior.

However, the current implementation is not yet a complete governance enforcement system. Several important locks are represented only as documentation or partial primitives. Others are enforced locally but not proven across all entry points. The largest remaining governance gaps are identity promotion/VALIDATED artifacts, full evidence binding, retrieval failure routing, EEO/hardware approval, persisted HALT mode, conflict artifacts and user arbitration, complete determinism binding, and durable execution approval.

The right implementation strategy is to strengthen the existing core and connect all entry points to it—not to create another governance engine or a second execution authority.

**Accurate status:** recovered governance is partially complete; core typed enforcement primitives are present; end-to-end enforcement across the PEIS system is incomplete and not yet demonstrated by tests.

**Verification limits:** this is a static assessment of the current repository source, documentation, test inventory, and recovered historical excerpts. No tests were executed and no code was changed.

---

**End of Formal Governance Lock Enforcement and Cross-System Conformance Assessment.**
