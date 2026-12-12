# PEIS — Multi-Agent Operating and Conflict Resolution Contract

**Document class:** Recovered governance contract and implementation-conformance assessment  
**Version:** 1.0  
**Status:** Historical Locks 15, 17, and 18 recovered as binding; runtime conformance incomplete  
**Scope:** User, local AI, ChatGPT/OpenAI, PEIS control plane, conflict handling, HALT behavior, and gateway interaction controls  
**Primary sources:**  
- `extracted_chats/PEIS Planning Review_69ce7d11-082c-83e8-9523-b2bf00c68cb2.md`
- `extracted_chats/Orchestrator for Multi-Agent Interaction_69cecc12-d290-83e8-b2fb-c33bdd7e739f.md`
- `docs/FORMAL_GOVERNANCE_LOCK_REGISTER.md`
- Current source under `src/peis/core/` and `src/peis/runtime/gateway/`

---

## 1. Purpose and authority

This document consolidates three separately finalized historical governance decisions:

- **Lock 15 — Multi-Agent Operating Contract**
- **Lock 17 — HALT System Behavior (Post-HALT Mode)**
- **Lock 18 — Multi-Agent Conflict Resolution**

These locks define the binding operating boundaries for multi-agent participation and the required behavior when agents disagree or the system enters a terminal halt state.

They are not a proposal to redesign the PEIS authority model.

The central doctrine is:

> Agents propose. PEIS enforces. The user decides.

No model, provider, frontend, runtime adapter, or PEIS subsystem may exceed its assigned authority.

## 2. Lock 15 — Multi-Agent Operating Contract

**Historical status:** LOCKED — FINALIZED AND BINDING  
**Scope:** User + Local AI + ChatGPT + PEIS Control Plane

### 2.1 Role and authority definitions

#### User — authority layer

The user holds final decision authority and may:

- halt the system;
- approve or reject actions;
- override agent outputs;
- resolve disagreements;
- modify or replace proposed inputs;
- require a new evaluation.

No subsystem may override the user.

#### Local AI — memory and retrieval layer

Responsibilities:

- retrieve prior PEIS artifacts;
- provide grounded context and relevant history;
- surface prior successes, failures, and corrections as appropriately classified examples;
- suggest grounded inputs;
- provide additional context when requested by the orchestration sequence.

Prohibitions:

- making authoritative decisions;
- generating or declaring authoritative plans;
- bypassing PEIS validation;
- defining identity or policy;
- independently authorizing execution.

Local AI output is untrusted candidate or advisory material until accepted through the PEIS authority path.

#### ChatGPT — reasoning and adjudication layer

Responsibilities:

- refine and structure candidate plans;
- critique outputs;
- resolve ambiguity within the assigned reasoning role;
- provide bounded second-pass repair/adjudication when escalation requires it.

Prohibitions:

- executing actions;
- bypassing the validator;
- inventing capabilities;
- overriding PEIS validation;
- overriding policy or the user.

ChatGPT's reasoning output is not execution authorization.

#### PEIS Control Plane — enforcement layer

Responsibilities:

- schema and plan validation;
- capability legality enforcement;
- authority and evidence binding;
- artifact generation and persistence;
- determinism enforcement;
- stop-state enforcement;
- execution authorization and governed dispatch.

PEIS has final system authority over what is valid, what may execute, and what becomes an authoritative artifact, subject to the user's higher decision authority.

### 2.2 Authority hierarchy

| Layer | Authority |
|---|---|
| User | Final / absolute decision authority |
| PEIS | Governance and enforcement authority |
| ChatGPT | Reasoning and adjudication only |
| Local AI | Retrieval and advisory context only |

This hierarchy is not a model-quality ranking. A more capable model does not gain more authority.

### 2.3 Default turn order

The historically locked default cycle is:

1. Local AI retrieves and suggests, unless retrieval is unnecessary.
2. ChatGPT refines and structures.
3. Local AI may provide additional context.
4. ChatGPT performs final critique and stabilization.
5. PEIS validates, accepts, or rejects.

Rules:

- Local AI initiates unless no retrieval is needed.
- ChatGPT produces the final structured candidate before PEIS validation.
- PEIS is always the final gate before execution.
- The cycle is bounded; agents do not converse indefinitely.

### 2.4 Turn budget

Default maximum per cycle:

- Local AI: 2 turns.
- ChatGPT: 2 turns.

Exceeding the budget forces escalation to the user. The budget is a hard anti-runaway control, not a target that must always be consumed.

A successful early validation or a hard failure may end a cycle before the full budget is used.

### 2.5 User stop instruction

If the user issues `stop` or an equivalent instruction:

- immediately stop all agent interaction;
- freeze the current state;
- do not allow another agent turn;
- do not continue autonomously;
- await explicit user instruction.

A stop instruction is not permission to finish the current conversational cycle or silently complete a pending repair. Runtime cancellation semantics for a request already inside a provider call are addressed separately in Section 8 because the historical gateway design explicitly distinguished between stopping between requests and interrupting an active request.

### 2.6 Escalation conditions

Escalate to the user when:

- validation fails after the permitted repair path;
- ambiguity cannot be resolved deterministically;
- disagreement persists;
- required data is unavailable under the applicable retrieval-failure contract;
- a conflict or HALT stop state is entered;
- the configured agent turn budget is exceeded.

### 2.7 Artifact boundary

Persisted PEIS artifacts include:

- validated plans;
- failure cases;
- correction cases;
- escalation payloads;
- decision artifacts.

Ephemeral information includes:

- ordinary conversational exchanges;
- intermediate agent suggestions;
- raw reasoning traces.

No authoritative artifact may be created without the applicable validation pass, snapshot binding, and determinism envelope. Artifacts—not hidden model state—are the durable memory across runs.

The artifact boundary does not prohibit preserving raw model output when required as evidence inside a defined failure or audit artifact. It prohibits treating unvalidated intermediate material as an authoritative PEIS artifact.

### 2.8 Prohibited operating behavior

The system must never:

- allow Local AI to make authoritative decisions;
- allow ChatGPT to bypass validation;
- execute without PEIS approval;
- resolve unresolved disagreement without user arbitration;
- permit infinite agent loops;
- promote artifacts from unvalidated data;
- silently change authority boundaries based on model/provider identity.

## 3. Lock 18 — Multi-Agent Conflict Resolution

**Historical status:** LOCKED — FINALIZED AND BINDING  
**Scope:** Multi-agent interactions where Local AI, ChatGPT, or PEIS outputs disagree.

### 3.1 Conflict definition

A conflict exists when multiple agents produce incompatible outputs that cannot be deterministically reconciled under the active schemas, policies, evidence, and authority rules.

The five mandatory conflict classes are:

1. **STRUCTURAL** — different plan structures, incompatible schemas, or outputs that cannot be aligned.
2. **SEMANTIC** — same or similar structure but different meaning, conclusions, or actions.
3. **AUTHORITY** — disagreement involving identity, policy, or decision outcomes.
4. **VALIDATION** — one output passes validation while another fails, or outputs produce incompatible valid structures.
5. **RETRIEVAL** — local retrieval provides evidence that contradicts the reasoning-layer conclusion.

A conflict is not merely a difference in wording or harmless formatting. The system must compare structure, legality, meaning where applicable, and evidence alignment. If a deterministic rule resolves a difference without changing intent or authority, that is not an unresolved conflict. If it cannot be resolved deterministically, the conflict must be surfaced.

### 3.2 Conflict detection timing

Conflict detection is required:

- after both relevant agents have produced outputs;
- before validation is finalized;
- before execution.

The control plane must not allow an unresolved conflict to disappear because one output happened to be processed later or was easier to parse.

### 3.3 Mandatory conflict artifact

The historically locked artifact shape is:

```json
{
  "conflict_record_id": "conf_<deterministic_id>",
  "conflict_type": "STRUCTURAL | SEMANTIC | AUTHORITY | VALIDATION | RETRIEVAL",
  "agents_involved": [
    "local_ai",
    "chatgpt"
  ],
  "inputs": {
    "local_ai_output": "...",
    "chatgpt_output": "..."
  },
  "conflict_summary": "string",
  "conflict_details": "string",
  "evidence_binding": {},
  "policy_snapshot_id": "pol_<id>",
  "determinism_envelope": {},
  "stop_state": "CONFLICT",
  "requires_human_resolution": true,
  "created_at_utc": "timestamp"
}
```

Field semantics:

- `conflict_record_id`: deterministic identity derived from the canonical conflict content and determinism inputs.
- `conflict_type`: exactly one of the five defined classes.
- `agents_involved`: identifies all agents whose outputs materially participate in the conflict.
- `inputs`: preserves the conflicting outputs or immutable references to them. The historical example names Local AI and ChatGPT outputs; the final schema must allow a PEIS-originated conflict without pretending it came from a model.
- `conflict_summary` and `conflict_details`: human-readable description; they do not replace the preserved inputs.
- `evidence_binding`: binds the evidence used in the comparison.
- `policy_snapshot_id`: binds the governing policy.
- `determinism_envelope`: binds all output-affecting context under the applicable determinism contract.
- `stop_state`: exactly `CONFLICT`.
- `requires_human_resolution`: true.
- `created_at_utc`: UTC timestamp, excluded from deterministic identity.

The historical example is a contract sketch, not a formal JSON Schema. The repository must add a strict, versioned schema before treating this as a fully implemented artifact type.

### 3.4 Resolution rule — user arbitration only

The only permitted resolution for an unresolved conflict is user arbitration.

The user may:

- select one of the outputs;
- modify an output;
- request regeneration;
- override both outputs with a new direction.

The system must then:

1. represent the user's chosen resolution as new input;
2. create a new evaluation context;
3. bind a new determinism envelope;
4. create a new artifact chain;
5. preserve the original conflict artifact unchanged.

The user resolution is not a mutation of the original agent outputs or conflict record.

### 3.5 Prohibited resolution strategies

The system must not:

- automatically select the “best” output;
- heuristically merge incompatible outputs;
- prefer ChatGPT over Local AI;
- prefer Local AI over ChatGPT;
- silently retry until the agents converge;
- suppress or downgrade the conflict;
- execute while an unresolved conflict exists.

### 3.6 Stop-state integration

Every unresolved multi-agent conflict produces:

```text
StopState.CONFLICT
```

The conflict enters escalation, blocks execution, and requires user intervention.

A conflict does not automatically mean the system has entered HALT MODE. The conflict must be resolved by the user or escalate to `HALT_CONFLICT` when the separate halt conditions are met.

## 4. Lock 17 — HALT System Behavior (Post-HALT Mode)

**Historical status:** LOCKED — FINALIZED AND BINDING  
**Scope:** All runtime behavior after `HALT_CONFLICT` or `HALT_STRUCTURAL`.

### 4.1 Core principle

A HALT state is non-recoverable within the current evaluation context. The system preserves state, prevents unsafe progression, remains inspectable, and requires explicit user action to continue.

The two HALT states are:

- `HALT_CONFLICT`
- `HALT_STRUCTURAL`

They are terminal and non-resumable within the same evaluation context.

### 4.2 HALT MODE behavior

Upon entering either HALT state, the system must enter HALT MODE.

| Operation | HALT MODE |
|---|---|
| Execute plans | Prohibited |
| Dispatch actions | Prohibited |
| Generate new plans in halted context | Prohibited |
| Automatic retries | Prohibited |
| Automatic repair/recovery | Prohibited |
| Fallback strategies | Prohibited |
| Inspect persisted artifacts | Allowed, read-only |
| Query stored data | Allowed, read-only |
| Retrieve history | Allowed, read-only |
| Explain failure state | Allowed, read-only |
| Modify existing artifacts | Prohibited |
| Update identity or registries | Prohibited |
| Record the HALT artifact itself | Allowed |

No side effects are allowed while halted, except the explicit creation of the HALT record itself.

### 4.3 Mandatory HALT artifact

The historically locked artifact shape is:

```json
{
  "halt_record_id": "halt_<deterministic_id>",
  "halt_type": "HALT_CONFLICT | HALT_STRUCTURAL",
  "triggering_artifact_id": "string",
  "reason": "string",
  "evidence_binding": {},
  "policy_snapshot_id": "pol_<id>",
  "determinism_envelope": {},
  "requires_human_action": true,
  "halted_at_utc": "timestamp"
}
```

Requirements:

- every HALT produces a persisted record;
- `halt_type` is exactly `HALT_CONFLICT` or `HALT_STRUCTURAL`;
- `triggering_artifact_id` identifies the artifact or evaluation condition that caused the halt;
- evidence, policy, and determinism bindings are mandatory;
- `requires_human_action` is true;
- `halted_at_utc` is UTC and excluded from deterministic identity.

This is a historically locked shape, but a formal versioned JSON Schema and dedicated HALT artifact store were not found in the inspected repository.

### 4.4 Human recovery

Exit from HALT MODE requires explicit user intervention.

The user may:

- modify input parameters;
- resolve the conflict manually;
- approve an override where the governing policy permits it;
- restart evaluation with a new context.

The system must not:

- resume automatically;
- reuse the halted evaluation context;
- silently rerun with modified assumptions;
- downgrade HALT to a softer stop state;
- mutate or overwrite halted artifacts.

### 4.5 Deterministic recovery

Recovery always creates a new evaluation context, including:

- a new determinism envelope;
- new artifact identities;
- a new evidence/policy binding as required;
- a new artifact chain.

The original halted artifacts remain immutable historical records. A recovery attempt cannot turn the original evaluation into a successful one by editing its state.

### 4.6 HALT type semantics

**HALT_CONFLICT**

Used for conditions such as conflicting authoritative data or unresolved identity/policy contradictions.

Requires human resolution of the conflict.

**HALT_STRUCTURAL**

Used for schema violations, missing required invariants, or invalid system structure/state.

Requires correction of the underlying structure or configuration before a new evaluation begins.

### 4.7 Cross-lock integration

- Lock 7: stop-state algebra enforcement.
- Lock 11: retrieval failure behavior may trigger halt under its applicable rules.
- Lock 15: all agents stop immediately.
- Lock 16: HALT artifacts are deterministic.
- Lock 18: unresolved conflict is represented and blocks execution; a qualifying terminal condition may escalate to HALT_CONFLICT.

## 5. Distinguishing CONFLICT from HALT

These states must not be conflated.

| Property | CONFLICT | HALT_CONFLICT / HALT_STRUCTURAL |
|---|---|---|
| Meaning | Unresolved incompatibility requiring user arbitration | Terminal safety condition in current evaluation |
| Execution | Blocked | Disabled |
| Planning | No progression through unresolved conflict | Disabled in halted context |
| Automatic retries | Prohibited for conflict resolution | Prohibited |
| Read-only inspection | Allowed | Allowed |
| User intervention | Required to resolve | Required to recover |
| Existing artifacts | Immutable | Immutable |
| Recovery | New evaluation after user resolution | New evaluation after root-cause correction and explicit user action |

The repository's StopState algebra defines all of these values. The implementation must preserve their distinct meanings and must not map every conflict directly to a HALT.

## 6. Current repository implementation assessment

This section compares the recovered contracts with source files on the current default branch. It is a source inspection, not a claim that tests were executed in this review.

### 6.1 Present implementation

| Contract area | Current source | Finding |
|---|---|---|
| Authority classes | `src/peis/core/authority.py` | Present: authoritative, derived-authoritative, advisory, descriptive |
| Authority binding | `src/peis/core/authority.py` | Present: immutable binding object and enforcement helpers |
| Stop-state enum | `src/peis/core/stop_states.py` | Present: RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT, HALT_CONFLICT, HALT_STRUCTURAL |
| StopDecision | `src/peis/core/stop_states.py` | Present: immutable decision with evidence/policy IDs and non-resumable HALT invariant |
| Stop-state helpers | `src/peis/core/stop_states.py` | Present: terminal/halt/progression and severity helpers |
| Gateway turn limits | `src/peis/runtime/gateway/config.py` | Present: defaults of two local and two OpenAI turns, four total |
| Gateway cancellation configuration | `src/peis/runtime/gateway/config.py` | Configuration fields present |
| Gateway approval configuration | `src/peis/runtime/gateway/config.py` | Configuration field present |
| Gateway provider order | `src/peis/runtime/gateway/orchestrator.py` | Local provider invoked before OpenAI in its loop |
| Single final gateway response | `src/peis/runtime/gateway/api.py` | Present: returns one assistant completion payload |

### 6.2 Missing or incomplete implementation

1. **No conflict artifact model/schema was found.** Lock 18 requires a persisted deterministic conflict record. The inspected repository has StopState.CONFLICT but no dedicated conflict record type, schema, or persistence path.
2. **No HALT artifact model/schema was found.** StopDecision exists, but it is not the same artifact as the required `halt_record_id` record with triggering artifact, determinism envelope, and mandatory human-action flag.
3. **No explicit HALT MODE runtime gate was found in the inspected gateway.** The stop-state algebra exposes helpers, but the gateway orchestrator does not bind a StopDecision or demonstrate a pre-provider/pre-execution HALT check.
4. **No multi-agent conflict detection stage was found in the gateway orchestrator.** It exchanges candidate payloads and accepts the first parseable plan; it does not formally compare both agent outputs for structural, semantic, authority, validation, and retrieval conflicts.
5. **The gateway can short-circuit on Local AI output.** The current orchestrator returns as soon as the local output parses as the required JSON shape. This does not demonstrate the historical rule that ChatGPT produces the final structured candidate before PEIS validation.
6. **The gateway validates a narrow action shape, not the complete PEIS planning authority contract.** The inspected gateway uses a hard-coded allowed action set containing `run_pytest`; it does not bind a PlanningSessionSnapshot, policy snapshot, evidence binding, or frozen capability inventory in this orchestrator.
7. **Mid-flight cancellation is not implemented by the inspected API.** The historical orchestration chat explicitly distinguished between stopping between requests and interrupting an active provider call. The latter requires a run/session ID, tracked active state, and a cancellation action. The current chat-completions API has no such cancellation endpoint or active-run manager.
8. **Approval is configuration, not a demonstrated first-class gate.** `require_approval` exists in GatewayConfig, but the inspected API/orchestrator does not expose an approval-pending state, approval decision endpoint, or durable approval record.
9. **Turn limits are configured but not equivalent to the full Lock 15 contract.** The loop enforces per-agent/total budgets, but there is no demonstrated user arbitration state or conflict-driven forced escalation.
10. **The current gateway returns one final assistant message.** This matches one earlier interface decision in the historical orchestrator conversation. Later in the same historical conversation, the user explicitly rejected the hidden-agent/single-output interaction as the wrong experience and clarified the intended experience as two AI agents communicating with the user and each other, with visible messages and mid-flow steering. The architecture document also preserves this historical contradiction. The current one-response API does not implement that later clarified interaction model.
11. **No durable gateway-run persistence is enabled by default.** Current configuration defaults `persist_gateway_runs` to false. This is not by itself a Lock 15 violation because ephemeral exchanges are intentionally not PEIS artifacts, but it means run IDs, cancellation state, approvals, and conflict review cannot be assumed to be durable.
12. **Stop-state tests are minimal.** The inspected `test_core_stop_states.py` contains a basic property test. It does not establish the full Lock 17 HALT MODE behavior, conflict artifact creation, user-only arbitration, immutable recovery, or cancellation/approval behavior.

### 6.3 Historical interface decision requiring explicit reconciliation

The historical orchestrator conversation contains two sequential interface positions:

- Earlier: all agent coordination occurs behind the API boundary and Open WebUI receives one final response; agent messages are not injected as separate UI messages.
- Later: the user explicitly identified that hidden agents and a single collapsed output were not the desired interaction model. The desired experience was two agents visibly communicating with the user and each other, with the user able to interrupt or steer mid-flow.

The later correction is the more recent clarification of the user's intended experience. It should not be erased or silently treated as if the earlier single-output design fully satisfied the requirement.

The current repository implements the single-response pattern. This document records the mismatch; it does not silently redesign the gateway or claim the visible multi-speaker experience is implemented.

## 7. Required implementation work

Implementation should follow this order, keeping the existing core stop-state and authority abstractions rather than creating parallel equivalents.

1. **Formalize the conflict artifact schema.** Add a versioned strict schema for the Lock 18 record, including deterministic identity, all involved agents, immutable output references/content, evidence/policy bindings, determinism envelope, and `CONFLICT` state.
2. **Formalize the HALT artifact schema.** Add a versioned strict schema for the Lock 17 halt record. Keep it distinct from StopDecision.
3. **Add canonical persistence for conflict and HALT artifacts.** Ensure immutable writes, deterministic IDs, and resolvable triggering-artifact lineage.
4. **Implement conflict detection in the control plane.** Compare outputs before validation finalization and execution. Do not silently choose or merge incompatible outputs.
5. **Implement user arbitration as an explicit state transition.** Capture the user's selection/modification/regeneration/override as new input and start a new evaluation context.
6. **Implement HALT MODE as an enforced runtime gate.** Check the authoritative stop state before model calls, planning, execution, and side-effecting operations. Permit only read-only inspection and the explicit HALT record write.
7. **Implement new-context recovery.** Require explicit user action, root-cause correction, new evidence/policy context where required, new determinism envelope, and new artifact IDs.
8. **Implement active-run cancellation.** Add run IDs, tracked active state, cancellation requests, provider-call timeout/cancellation boundaries, and a deterministic terminal outcome for cancelled runs. A user stop must prevent subsequent agent turns.
9. **Implement first-class approval gates.** Represent draft, awaiting approval, approved-to-continue, rejected, and cancelled states. Approval must be explicit and bound to the exact candidate/context being approved.
10. **Reconcile the gateway interaction contract.** Implement the later clarified visible multi-agent conversation experience without granting agent messages authority or bypassing the PEIS control plane. Preserve the one-final-response API only if it remains as a separate compatibility mode, not as a substitute for the intended interaction.
11. **Enforce and test turn budgets.** Ensure no more than two turns per agent per cycle, and force user escalation when the budget is exhausted without a valid resolution.
12. **Add end-to-end governance tests.** Cover every conflict class, prohibited automatic resolution, user arbitration, immutable original conflict records, HALT read-only mode, blocked planning/execution, explicit new-context recovery, cancellation, approval, and turn-budget enforcement.

## 8. Acceptance criteria

Locks 15, 17, and 18 are implemented only when all of the following are demonstrated:

- agent roles and authority boundaries are enforced in code;
- Local AI cannot make authoritative decisions or authorize execution;
- ChatGPT cannot bypass validation, expand capabilities, or override policy;
- PEIS remains the validation, artifact, stop-state, and execution enforcement layer;
- local-first turn ordering and two-turn-per-agent budgets are enforced;
- a user stop prevents any subsequent agent interaction;
- active requests can be cancelled through an explicit tracked-run mechanism;
- required approval is a real stateful gate, not merely a configuration flag;
- all unresolved conflicts are detected and persisted;
- each conflict class is represented by the correct conflict type;
- no agent is preferred and no heuristic merge or silent retry resolves a conflict;
- only the user can arbitrate unresolved conflict;
- every conflict blocks execution until resolved;
- every HALT creates a persisted HALT artifact;
- HALT MODE blocks planning, execution, dispatch, retries, and mutation;
- read-only inspection remains available during HALT MODE;
- HALT recovery requires explicit user action and a new evaluation context;
- halted/conflict artifacts are never mutated to represent recovery;
- automated tests prove these invariants without requiring live model providers.

---

## 9. Related governance decisions and status caveats

### 9.1 Lock 16 — Determinism Envelope

Lock 16 is a separate finalized contract. Conflict and HALT artifact identity must use the applicable canonical determinism envelope and payload rules. This document does not redefine that envelope.

### 9.2 Lock 19 — Artifact Store Location

The current `FORMAL_GOVERNANCE_LOCK_REGISTER.md` explicitly classifies Lock 19's proposed `data/planning_artifacts/` path as **proposed, not verified as finalized or binding**. Therefore this document does not elevate the Lock 19 path into a finalized governance requirement for conflict/HALT persistence. The storage location for these new artifact types must follow the repository's approved storage architecture and any later confirmed Lock 19 decision.

### 9.3 Stop-state algebra

The current `src/peis/core/stop_states.py` already defines the canonical stop-state enum and basic immutable StopDecision object. New conflict/HALT implementation must reuse this algebra and extend the existing record/artifact architecture without introducing subsystem-local stop-state enums.

---

**End of Multi-Agent Operating and Conflict Resolution Contract.**
