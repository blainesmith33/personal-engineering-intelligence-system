# PEIS — Planning Control Plane Architecture Specification

**Document class:** Recovered architecture specification  
**Version:** 1.0 (historical design consolidation)  
**Status:** Architecture recovered; implementation conformance remains incomplete  
**Primary scope:** Planning control plane, multi-agent coordination boundary, model/provider integration, and frontend integration  
**Repository branch:** `main`

> **Recovery provenance:** Consolidated from the historical PEIS conversation exports, principally:
>
> - `extracted_chats/PEIS Environment Design_69c9e242-3c84-83e8-892b-6d71f5fdb7b9.md`
> - `extracted_chats/Orchestrator for Multi-Agent Interaction_69cecc12-d290-83e8-b2fb-c33bdd7e739f.md`
> - `extracted_chats/PEIS Planning Review_69ce7d11-082c-83e8-9523-b2bf00c68cb2.md`
> - `extracted_chats/PEIS Conversation Layer_69ceb26c-5fdc-83e8-b08a-9496fef66981.md`
> - `extracted_chats/PEIS - IMP cont a_69c9a38e-4114-83e8-87f4-5f888dce02a6.md`
>
> This document preserves the architecture decisions and identifies unresolved historical integration choices. It is not a claim that the current repository fully implements the architecture. Where historical conversations describe different integration approaches, both are recorded and the conflict is made explicit rather than silently resolved.

---

## 1. Mission and architectural objective

The Planning Control Plane is the persistent, governed subsystem that converts a user objective and a fixed planning context into a validated PEIS plan, and coordinates the bounded use of local AI and ChatGPT where required.

The objective is not to build a toy chatbot, a prompt-only workflow, or a temporary relay script. It is to provide a durable runtime whose behavior is defined by versioned artifacts, explicit contracts, deterministic orchestration policy, and PEIS validation.

The intended operating environment brings together:

- the user, who retains final authority;
- Open WebUI, the user's existing shared interaction environment;
- a local model (historically Qwen 2.5 3B via Ollama), used for grounded memory/retrieval and first-pass drafting;
- ChatGPT/OpenAI, used for reasoning, critique, and bounded adjudication;
- PEIS, which owns governed planning, validation, execution, stop-state enforcement, and durable artifact records.

The durable unit is not a chat transcript. It is:

**versioned artifacts + deterministic runtime orchestration + governed execution.**

A fresh session should be reconstructible from stored artifacts and the active versioned runtime contracts, not dependent on a prior conversation remaining in context.

## 2. Component responsibilities and authority boundaries

### 2.1 User — final authority

The user defines objectives and constraints, approves or rejects consequential actions, arbitrates unresolved agent conflicts, and may stop the process. No model or PEIS subsystem may override the user's authority.

### 2.2 Open WebUI — interaction environment / frontend

Open WebUI is the user's chat interface and interaction environment. It is not the PEIS authority layer and is not the durable source of planning state.

Historical discussions establish that the user already had Open WebUI running with the local model and ChatGPT available in the environment. The conversation-layer correction explicitly distinguished the shared Open WebUI room from PEIS: Open WebUI is where the user interacts with the models; PEIS is a governed backend subsystem, not the mechanism that makes the two model identities appear in the same chat room.

Open WebUI must not be treated as the authority for capability legality, validation, execution, or durable planning artifacts.

### 2.3 Local AI — memory/retrieval and bounded draft layer

The local model's responsibilities are:

- retrieve relevant prior PEIS artifacts and project context;
- surface grounded history and relevant examples;
- produce a structured first-pass draft when planning is requested;
- use only the capability/action surface supplied by the bound session context.

It is not authoritative. It cannot define identity or policy, authorize actions, bypass validation, or cause execution. Its output is untrusted candidate material until PEIS validates it.

The environment design specifically selected Qwen as a structured draft generator, not a trusted plan generator and not a pure template selector.

### 2.4 ChatGPT — reasoning and adjudication layer

ChatGPT's responsibilities are:

- refine and critique the local model's draft;
- diagnose structural or capability misuse when deterministic repair is insufficient;
- resolve ambiguity where reasoning is required;
- provide a constrained repair candidate under the escalation contract.

ChatGPT should not be a constant babysitter or the first drafter on every ordinary planning request. The original planning-environment decision places ChatGPT on the exception/adjudication path after deterministic validation/repair fails or ambiguity, failure, or governance-sensitive conditions require escalation.

ChatGPT cannot execute actions, expand the capability inventory, override policy, bypass PEIS validation, or overrule the user.

### 2.5 PEIS — governed planning and execution authority

PEIS owns:

- authoritative schemas and capability legality;
- policy and session-context binding;
- request normalization;
- deterministic prompt/grounding assembly;
- validation and deterministic repair;
- escalation policy and adjudication boundary;
- stop-state and conflict enforcement;
- validated-plan emission;
- execution and execution-result artifacts;
- durable planning artifact persistence and replay support.

A model response is never itself an executable authorization. PEIS validation is the hard gate.

## 3. System topology

The architecture has four logical planes plus the user-facing environment.

```
                         USER
                          |
                          v
             OPEN WEBUI / OTHER CLIENTS
              (interaction and display)
                          |
                          v
              PEIS EXTERNAL API / GATEWAY
                          |
                          v
             PLANNING CONTROL PLANE
      +---------------------------------------+
      | Request normalization                 |
      | Session snapshot binding              |
      | Grounding/context assembly            |
      | Model/provider adapters               |
      | Deterministic orchestration           |
      | Validation and deterministic repair  |
      | Escalation / adjudication routing     |
      | Artifact persistence and replay       |
      +---------------------------------------+
             |                       |
             v                       v
       LOCAL MODEL                CHATGPT
       memory / retrieval         reasoning /
       first draft                adjudication
             |                       |
             +-----------+-----------+
                         |
                         v
                PEIS VALIDATION GATE
                         |
               +---------+---------+
               |                   |
             INVALID              VALID
               |                   |
        Escalate / HALT             v
                           VALIDATED PLAN ENVELOPE
                                     |
                                     v
                              PEIS EXECUTION
                                     |
                                     v
                           EXECUTION RESULT ARTIFACT
                                     |
                                     v
                          ARTIFACT STORE / RETRIEVAL
```

The local model and ChatGPT are bounded service/provider participants. The control plane owns their invocation order and contracts. Open WebUI is a client/environment, not the control plane itself.

## 4. Authority and grounding precedence

The environment explicitly chose three grounding mechanisms with this precedence:

1. **Schema-constrained generation and allowed-action surface** — strongest constraint.
2. **Strict system prompt / role contract** — defines agent role and output behavior within the schema/action boundary.
3. **Retrieval context from PEIS artifacts and documentation** — supporting context only.

Retrieved prose cannot override schemas, policy, or the capability inventory. Prompt wording cannot authorize an action excluded by the canonical capability surface. Local or remote model outputs remain untrusted until validated.

### 4.1 Canonical planning inputs

At generation time, the planning runtime binds:

- capability inventory manifest/snapshot;
- action-type and plan schemas;
- current policy snapshot;
- prompt pack / role-contract version;
- a small curated set of valid PlanRecord examples;
- recent successful execution artifacts only when relevant;
- curated failure and correction examples as instructional context.

Broad raw execution history is not an authoritative planning source. Failures and corrections are instructional examples; they do not become policy or capability authority.

### 4.2 Domain invention prevention

Invalid action domains must be prevented by architecture, not merely discouraged by prompt text. The runtime supplies the allowed action surface and validates every generated action against the canonical capability registry/snapshot. Unknown or illegal actions are rejected.

## 5. Session snapshot and determinism

Every planning session must begin with a materialized, immutable `PlanningSessionSnapshot`. No model draft may be generated before a valid snapshot exists.

The snapshot binds the planning environment, including:

- capability inventory snapshot ID;
- policy snapshot ID;
- grounding corpus version;
- model provider and model ID;
- model revision/hash when known;
- prompt pack version;
- plan schema version;
- action schema version;
- curated examples set ID;
- correction cases set ID;
- session ID and startup-state hash.

The snapshot is immutable. All drafts, validation reports, escalation payloads, correction cases, and validated plan envelopes created during the session must reference it.

If capability inventory, policy, schema, prompt pack, model version, or grounding corpus changes, the prior snapshot is stale for new planning. A new snapshot/evaluation context is required. Capability inventory is refreshed at startup and bound for the session; it is not silently re-queried or changed for each prompt.

The determinism target is the validated plan envelope under identical validated inputs. If a probabilistic raw draft varies, the raw output must remain recorded as evidence; PEIS still enforces a stable validation/authority boundary and creates appropriately bound artifacts.

## 6. Planning Control Plane lifecycle

The lifecycle is code-level policy, not an informal conversational routine.

### Phase A — startup and context binding

1. Load canonical schemas.
2. Enumerate the registered capabilities and build the canonical capability manifest.
3. Load the current policy snapshot.
4. Load the versioned prompt pack and role contract.
5. Build or load the versioned grounding corpus.
6. Select curated examples and relevant prior successes.
7. Materialize the immutable PlanningSessionSnapshot.
8. Expose only that bound snapshot to the planning session.

No planning proceeds if required inputs are missing, invalid, or inconsistent.

### Phase B — request normalization

Convert the user's natural-language request into a stable internal PlanningRequest containing at least:

- request ID;
- objective;
- explicit constraints;
- session snapshot reference.

The normalized request separates raw conversational phrasing from the structured planning input.

### Phase C — local draft generation

The local model receives only the information required by the fixed contract:

- role contract;
- required output schema;
- allowed capability/action inventory;
- policy constraints or approved policy summary;
- relevant curated grounding examples;
- normalized request and snapshot reference.

It returns an untrusted structured draft. It must not directly dispatch execution or declare its own output valid.

### Phase D — deterministic validation and repair

PEIS parses and validates the draft against the bound schemas, capability snapshot, policy, and session context.

The historical planning-environment design defines these result categories:

- `VALID`
- `REPAIRED_VALID`
- `ESCALATE_CHATGPT`
- `HARD_FAIL`

Deterministic repair may normalize structure, remove permitted syntactic defects, and reject or repair only within explicitly authorized rules. It cannot invent capabilities, weaken policy, or silently change the user's objective.

### Phase E — ChatGPT escalation / adjudication

ChatGPT is invoked only when deterministic repair cannot safely produce a valid plan, or when ambiguity, capability misuse, failure, conflict, or governance-sensitive conditions require reasoning.

The escalation bundle contains:

- original normalized request;
- local model draft;
- validator failure report;
- bound capability inventory snapshot;
- policy snapshot/summary;
- prompt pack version;
- minimal relevant curated examples;
- PlanningSessionSnapshot reference and determinism context.

ChatGPT's task is constrained repair/adjudication, not unconstrained replanning. It must preserve user intent, use only available capabilities, and return the required plan payload. Its output returns to PEIS validation. It cannot bypass the validator.

The later formal adjudicator contract (Lock 20) requires exactly one adjudication attempt, strict JSON output, no external data fetching, no missing-context inference, and no new capability introduction. If the adjudicated output fails validation, the process hard-fails; no retry loop is permitted.

### Phase F — validated plan and execution

Only a plan that passes PEIS validation may be emitted as a validated plan artifact. The validated plan is bound to its session snapshot, authority/evidence context, and determinism envelope as required by the applicable PEIS contracts.

Execution is a separate governed stage. PEIS's execution layer checks capability legality and authorization; model output alone never triggers execution.

### Phase G — persistence and learning substrate

Persist the appropriate artifacts:

- PlanningSessionSnapshot;
- CapabilityInventorySnapshot;
- PromptPackManifest and prompt pack versions;
- GroundingCorpusManifest and corpus versions;
- normalized PlanningRequest;
- draft and validation report where required for traceability;
- ValidatedPlanEnvelope;
- PlanningFailureCase;
- PlanningCorrectionCase;
- escalation/conflict/HALT artifacts where applicable;
- execution result artifacts.

Successful plans and correction examples may be curated into future grounding sets. Failure/correction material is instructional only and cannot become authority merely by being stored or retrieved.

## 7. Planning artifact contracts

The control plane is artifact-driven. The historical design identifies the following core artifact set.

| Artifact | Purpose |
|---|---|
| `CapabilityInventorySnapshot` | Frozen allowed-action surface for a session |
| `PolicySnapshotBinding` | Identifies policy context used during planning |
| `PromptPackManifest` | Versions system role, prompt, and output contract |
| `GroundingCorpusManifest` | Versions canonical schemas, policy summaries, and curated examples |
| `PlanningSessionSnapshot` | Immutable binding of all planning context |
| `PlanningRequest` | Normalized user objective and constraints |
| `DraftPlan` | Untrusted local-model candidate |
| `ValidationReport` | Structured validation result, errors, normalization, and classification |
| `PlanningFailureCase` | Captures failed draft and validation context |
| `PlanningCorrectionCase` | Links original failure to adjudicated/corrected result |
| `ValidatedPlanEnvelope` | Canonical PEIS-valid plan with validation and context bindings |
| `ExecutionResultRecord` | Records the result of separately authorized execution |

The required minimum planning outcome artifacts are `ValidatedPlanEnvelope`, `PlanningFailureCase`, and `PlanningCorrectionCase`. Their detailed field-level schemas belong in the separate Planning Artifact Schema Specifications document, not duplicated or redefined here.

## 8. Retrieval and grounding architecture

Retrieval is a context-construction service, not an authority source.

It selects a small, relevant subset from:

- validated plans;
- failure cases;
- correction cases;
- canonical schemas and approved policy summaries;
- curated successful execution examples when relevant.

It must not dump broad raw history into the model context. Selection and ordering must be deterministic under the same corpus and request inputs. The grounding corpus is versioned and bound into the session snapshot.

The runtime compiles machine-readable canonical artifacts into a typed grounding package with explicit sections:

- allowed actions;
- schema contract;
- policy constraints;
- validated examples;
- failure examples;
- correction examples.

The model receives a deterministic rendering of that package. Retrieval content never overrides the schema, policy, or capability snapshot.

## 9. Multi-agent coordination contract

The multi-agent interaction must be orchestrated outside informal UI prompt choreography. The runtime controls provider calls, turn limits, and the final validation gate.

The later governance contract (Lock 15) defines the default bounded interaction sequence:

1. Local AI retrieves/suggests (unless retrieval is unnecessary).
2. ChatGPT refines/structures.
3. Local AI may add context.
4. ChatGPT performs final critique/stabilization.
5. PEIS validates/accepts/rejects.

The planning-environment design also defines a narrower exception-path pattern for ordinary plan generation:

**local draft → deterministic validator/repair → ChatGPT only when required → PEIS revalidation.**

These are related but not identical flows. The former is a general multi-agent operating contract; the latter is the planning subsystem's efficient default path. The runtime must select the applicable flow by operation type and must not run unnecessary model turns merely to imitate a conversational pattern.

The user can stop the process at any time. Unresolved agent disagreement requires user arbitration. Turn budgets, stop behavior, and conflict handling are governed by Locks 15, 17, and 18 and must be enforced by runtime code.

## 10. Frontend and API integration boundary

### 10.1 Frontend independence

Open WebUI is the initial interaction frontend, not the owner of planning behavior. The same planning control plane should be reusable from:

- Open WebUI;
- CLI;
- a direct API client;
- future supported interfaces.

A new frontend must not require reimplementing planning policy or model coordination.

### 10.2 OpenAI-compatible gateway option

The historical multi-agent orchestrator hand-off proposed a single OpenAI-compatible gateway endpoint:

- accept a normal `/v1/chat/completions` request;
- extract the relevant user request;
- invoke the local model first;
- invoke ChatGPT/OpenAI using the local draft;
- enforce the strict output contract;
- return one final assistant response to Open WebUI.

The same hand-off explicitly prohibits external message injection into existing Open WebUI chats, replaying agent messages into the UI, undocumented chat-state APIs, or trying to make agents appear as separate UI speakers. The integration boundary is a normal supported model/backend request and one returned assistant response.

### 10.3 Historical integration distinction requiring explicit reconciliation

The extracted conversations contain two related but distinct descriptions:

1. The orchestrator hand-off proposes routing an Open WebUI model request through an OpenAI-compatible orchestrator gateway, with local AI then ChatGPT and one final response returned to the UI.
2. The later conversation-layer correction clarifies that the user's already-existing Open WebUI environment is the shared room where the user, local model, and ChatGPT are available, and that PEIS is a governed subsystem inside that environment—not the component that creates the shared room or makes the two models visible to each other.

These statements must not be collapsed into the inaccurate claim that PEIS itself is the chat room. The durable architecture is: Open WebUI owns the user-facing interaction environment; PEIS owns governed planning/execution functions; any gateway is an integration adapter used when a request is intentionally routed through it. Whether the gateway is the sole route for all shared-room messages or only a PEIS planning/model endpoint must be settled against the actual Open WebUI configuration and intended user workflow before further integration changes.

### 10.4 API behavior

The gateway's external contract should:

- validate request shape and supported roles/content;
- identify the user request without trusting client-supplied model output as authority;
- invoke the control plane through a stable service interface;
- enforce timeouts, cancellation, and bounded provider calls;
- return one normalized assistant response in the supported completion shape;
- return explicit errors for invalid requests, provider failure, validation failure, or HALT;
- avoid leaking credentials, hidden prompts, or internal provider secrets.

Streaming, tool/function calling, multiple visible agent speakers, and UI message injection are not assumed capabilities. They require separate verified design decisions.

## 11. Service boundaries and module ownership

The historical repository review explicitly rejected a sidecar/top-level `agent_orchestrator.py` as a permanent architecture. Runtime/orchestration and provider integration belong inside the PEIS package, with clear boundaries.

The intended ownership is:

| Concern | Architectural owner |
|---|---|
| HTTP API and OpenAI-compatible request/response | PEIS external gateway |
| Provider-specific Ollama/OpenAI calls | Provider adapters |
| Multi-agent turn policy and routing | Runtime orchestration |
| Planning request normalization and session binding | Planning control plane |
| Grounding/retrieval assembly | Planning retrieval/grounding service |
| Prompt contract rendering | Versioned prompt-pack builder |
| Draft validation and deterministic repair | Planning validator |
| Escalation and adjudication boundary | Planning escalation/adjudication service |
| Artifact persistence and retrieval | Artifact store |
| Capability legality and actual execution | PEIS execution subsystem |
| Stop-state, authority, evidence, determinism | PEIS core governance |

Planning modules should not become a second general-purpose provider router or a duplicate external gateway. The runtime should coordinate providers and call planning services through explicit interfaces.

## 12. Failure, conflict, cancellation, and HALT behavior

The control plane must not silently degrade.

- Missing or stale required session inputs: reject planning and require a valid new snapshot.
- Unknown/illegal action: validation failure; never execute.
- Deterministic repair succeeds: continue to validation result.
- Deterministic repair fails: escalate only under the defined policy.
- ChatGPT adjudication fails or returns invalid output: hard-fail; no unbounded retries.
- Required provider unavailable: return explicit failure; do not silently switch authority or invent output.
- Unresolved agent disagreement: create/retain conflict state and require user arbitration.
- User stop: stop all agent interaction and dispatch immediately.
- HALT_CONFLICT or HALT_STRUCTURAL: enforce the applicable HALT mode; no planning/execution progression in the halted evaluation context.
- Recovery from HALT: explicit user action and a new evaluation context, new bindings, and new artifacts.

The relevant governance locks are authoritative for detailed semantics: Locks 11, 13, 15, 16, 17, 18, and 20.

## 13. Security and operational requirements

- Provider credentials are loaded from protected runtime configuration/environment, never embedded in source or returned to clients.
- Provider endpoints, model identifiers, timeouts, turn budgets, and policy switches are configuration, not scattered hard-coded constants.
- External requests are validated before provider invocation.
- Model output is untrusted input and must be parsed and validated.
- No model may directly invoke execution capabilities.
- User cancellation and stop requests must be respected at the orchestration boundary.
- Logs and persisted artifacts must preserve traceability without exposing secrets.
- Prompt logging is opt-in and must not become an implicit source of authority.
- Each run must be traceable to its session snapshot, provider/model identity, prompt pack, capability inventory, policy, and retrieval context.
- Runtime behavior must be testable without requiring live provider credentials by using injected provider interfaces and deterministic fakes.

## 14. Current repository conformance assessment

This section records a source-level inspection of the repository at the time this document was recovered. It is deliberately separate from the intended design.

### 14.1 Components present

The repository contains:

- planning snapshot construction: `src/peis/planning/snapshot.py`;
- local draft generation and grounding assembly: `draft.py`, `retrieval.py`, `prompt_pack.py`;
- validation and draft pipeline: `validate.py`, `pipeline.py`;
- escalation and recovery: `escalation.py`, `recover.py`;
- planning runtime facade: `runtime.py`;
- provider adapters: `src/peis/runtime/providers/ollama.py` and `openai.py`;
- FastAPI gateway and OpenAI-compatible routes: `src/peis/runtime/gateway/api.py`, `schemas.py`, `main.py`;
- gateway orchestration: `src/peis/runtime/gateway/orchestrator.py`;
- a separate multi-agent `ConversationEngine`: `src/peis/planning/conversation_engine.py`;
- a separate PEIS record orchestration module: `src/peis/runtime/orchestrator.py`;
- a separate `src/peis/orchestration/orchestrator.py`.

### 14.2 Material conformance gaps and risks

The following are observable from the current source and must not be represented as completed architecture:

1. **Gateway is not yet visibly wired to the PlanningRuntime lifecycle.** The current gateway API calls `GatewayOrchestrator.run(user_message)` and returns its final output. It does not call `PlanningRuntime.run` or the planning artifact pipeline in the inspected API path.
2. **Gateway orchestration is a separate path.** The inspected `GatewayOrchestrator` directly invokes Ollama and OpenAI and uses a narrow hard-coded action allowlist (`run_pytest`). This is not equivalent to the full session-bound planning control plane.
3. **Gateway validation is not PEIS planning validation.** The gateway's local JSON extraction/acceptance path must not be mistaken for the full schema, capability snapshot, policy, evidence, and determinism validation boundary.
4. **Planning ConversationEngine has a different turn pattern.** It implements a fixed Local → ChatGPT → Local → ChatGPT sequence before calling PlanningRuntime. That differs from the planning environment's exception-path design, where ChatGPT is normally invoked only when deterministic repair fails. These paths need an explicit operation policy and must not both be treated as the universal default.
5. **Multiple orchestration modules exist.** The repository contains `src/peis/runtime/orchestrator.py`, `src/peis/runtime/gateway/orchestrator.py`, `src/peis/planning/conversation_engine.py`, and `src/peis/orchestration/orchestrator.py`. Their responsibilities and call relationships must be reconciled to prevent split-brain orchestration.
6. **Prompt pack and grounding are incomplete relative to the historical contract.** The current prompt builder renders a version string and retrieved examples, but the inspected implementation hard-codes a short action list and does not itself demonstrate full rendering of the authoritative capability manifest and policy snapshot described by the design.
7. **Snapshot binding is partial.** The snapshot builder accepts IDs/versions for capability, policy, grounding, model, and prompt context, but the inspected draft path only reads the prompt-pack version from the snapshot and retrieval is queried from the artifact store without an explicit corpus-version selector.
8. **Retrieval selection is rudimentary.** The current implementation uses keyword overlap for validated plans and stable ID ordering for failures/corrections. It is deterministic in a narrow sense, but does not yet implement the full curated, relevance-governed corpus/manifest design.
9. **The inspected gateway response path is synchronous and simplified.** It selects the last user message, creates the orchestrator during request handling, and returns one completion response. Streaming, full conversation-context semantics, robust cancellation propagation, and full run persistence are not established by this path alone.
10. **The strict multi-agent governance contract is not demonstrated end-to-end by the gateway.** Turn limits and provider calls exist, but user arbitration, conflict artifacts, stop-state/HALT integration, and PEIS validation are not shown as integrated in the gateway path inspected here.

These are reconciliation findings, not permission to start modifying code under this document. Implementation changes require a separate planned and verified work sequence.

## 15. Required architecture completion work

The following are the remaining architecture-to-implementation reconciliation targets:

1. Define one canonical runtime orchestration entry point and document the responsibilities of the other existing modules.
2. Establish the explicit integration contract between the Open WebUI shared environment, the PEIS gateway, and the planning runtime.
3. Route planning requests through the complete snapshot-bound Planning Control Plane rather than a parallel narrow gateway-only action path.
4. Ensure provider adapters are injected into the runtime and are independently testable.
5. Bind actual capability manifests, policy snapshots, prompt pack manifests, and grounding corpus versions into each session.
6. Implement a deterministic grounding pack builder from canonical machine-readable sources and curated artifacts.
7. Enforce the planning result taxonomy and single-pass adjudication contract at the control-plane boundary.
8. Integrate conflict, cancellation, user stop, and HALT behavior with orchestration.
9. Ensure validated plans, failures, corrections, escalation records, and execution results have traceable artifact lineage.
10. Add end-to-end tests for the supported frontend/API route using fake providers, plus separately controlled integration tests for actual Open WebUI and provider configuration.
11. Verify that the shared Open WebUI workflow behaves as intended without undocumented UI message injection or assumptions about hidden chat APIs.

## 16. Non-goals and prohibited shortcuts

The architecture does not authorize:

- a throwaway top-level relay/orchestrator as the permanent system;
- a second competing planning or orchestration subsystem;
- injecting messages into existing Open WebUI chats through undocumented endpoints;
- replaying agent outputs as fake UI speakers;
- relying on chat transcript state as durable planning state;
- treating retrieved text or model output as policy/capability authority;
- executing unvalidated model output;
- silent fallback to freeform generation or a different authority path;
- automatic resolution of unresolved agent conflicts;
- unbounded retries or repair loops;
- declaring the control plane complete merely because the local and OpenAI providers can each be called.

## 17. Acceptance criteria

The Planning Control Plane is architecturally complete only when all of the following are demonstrated:

1. A user request from the supported frontend reaches one canonical PEIS control-plane entry point.
2. The runtime normalizes the request and creates/reuses a valid immutable session snapshot.
3. The snapshot binds the exact capability, policy, schema, prompt, model, and grounding versions used.
4. The local model receives a bounded, deterministic planning context and returns an untrusted draft.
5. PEIS validates and repairs the draft against the bound canonical capability and schema contracts.
6. ChatGPT is invoked only under the defined escalation/adjudication conditions for planning, with the strict single-pass contract.
7. Every ChatGPT result is revalidated by PEIS; invalid results cannot proceed.
8. Unresolved conflict, user stop, provider failure, and HALT are handled explicitly and safely.
9. Validated plans and associated failure/correction/execution artifacts are persisted with deterministic lineage.
10. A later session can retrieve curated artifacts and reconstruct its context without depending on prior chat history.
11. The same control plane is usable through Open WebUI and other supported clients without duplicating planning policy.
12. Automated tests prove the boundaries with deterministic fake providers; integration tests verify the actual configured environment.

---

**End of recovered Planning Control Plane Architecture Specification.**
