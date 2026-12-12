# PEIS — Planning Control Plane and End-to-End Orchestration Conformance Assessment

**Document class:** Historical architecture reconciliation and current implementation assessment  
**Version:** 1.0  
**Status:** Intended control-plane architecture recovered; implementation remains split across disconnected entry paths  
**Scope:** User request intake, request normalization, startup/session binding, grounding assembly, local-model drafting, deterministic validation/repair, ChatGPT adjudication, artifact lineage, validated-plan admission, runtime orchestration, gateway integration, cancellation, conflict, HALT, and end-to-end conformance  
**Related governance and architecture documents:**
- `docs/PLANNING_CONTROL_PLANE_ARCHITECTURE.md`
- `docs/PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md`
- `docs/PLANNING_ARTIFACT_PERSISTENCE_AND_RETRIEVAL_LIFECYCLE.md`
- `docs/PROMPT_PACK_GROUNDING_CORPUS_AND_CURATED_LEARNING_LIFECYCLE.md`
- `docs/CAPABILITY_INVENTORY_AND_SESSION_SNAPSHOT_GOVERNANCE.md`
- `docs/CAPABILITY_AUTHORITY_REGISTRY_AND_DISPATCH_ENFORCEMENT_ASSESSMENT.md`
- `docs/DETERMINISTIC_EXECUTION_AND_VALIDATION_CONTRACT.md`
- `docs/FORMAL_GOVERNANCE_LOCK_REGISTER.md`
- `docs/GATEWAY_API_AND_MULTI_AGENT_INTERACTION_CONTRACT.md`
- `docs/MULTI_AGENT_OPERATING_AND_CONFLICT_RESOLUTION_CONTRACT.md`
**Historical sources inspected:**
- `extracted_chats/PEIS - IMP_69c96f01-a78c-83e8-8dc6-56418406f6f4.md`
- `extracted_chats/PEIS - IMP cont a_69c9a38e-4114-83e8-87f4-5f888dce02a6.md`
- `extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md`
- `extracted_chats/PEIS Conversation Layer_69ceb26c-5fdc-83e8-b08a-9496fef66981.md`
- `extracted_chats/Orchestrator for Multi-Agent Interaction_69cecc12-d290-83e8-b2fb-c33bdd7e739f.md`
- `extracted_chats/PEIS Environment Design_69c9e242-3c84-83e8-892b-6d71f5fdb7b9.md`
- `extracted_chats/PEIS Planning Review_69ce7d11-082c-83e8-9523-b2bf00c68cb2.md`

---

## 1. Executive assessment

PEIS's intended Planning Control Plane is a persistent, governed subsystem that converts a user objective into a validated PEIS plan. It coordinates the local model and ChatGPT under bounded, explicit rules; binds every evaluation to immutable context; validates model output using PEIS authority; persists artifacts with traceable lineage; and keeps execution separate from planning.

The intended architecture is not a chatbot, a free-form multi-agent group chat, or a prompt that tells two models to cooperate. Open WebUI is the user-facing interaction environment. PEIS provides the governed backend and OpenAI-compatible integration boundary. The local model is primarily the bounded first-pass drafter and retrieval consumer. ChatGPT is the constrained adjudicator for eligible exceptions in the planning path. PEIS—not either model—is the authority for schemas, capabilities, policy, validation, persistence, and execution admission.

The repository contains substantial pieces of this architecture:
- a deterministic core record orchestrator and typed runtime pipeline;
- an OpenAI-compatible FastAPI gateway;
- Ollama and OpenAI provider adapters;
- a separate planning draft/validation/recovery pipeline;
- a planning artifact store and retrieval selector;
- a PlanningRuntime facade;
- a multi-agent ConversationEngine.

The problem is not that these components do not exist. The problem is that they do not currently form one coherent, end-to-end control plane.

### 1.1 Principal finding

The current repository has several distinct paths that appear to orchestrate related work, but their contracts and call relationships are not unified:

1. `src/peis/runtime/orchestrator.py` is the internal deterministic PEIS record builder. It builds DecisionRecord, EvaluationRecord, and PlanRecord from already-authorized typed inputs. It is not the model/gateway orchestrator.
2. `src/peis/runtime/gateway/orchestrator.py` is the external local-model/OpenAI coordinator used by the FastAPI gateway. It currently uses a narrow hard-coded action list and does not call the full PlanningRuntime pipeline.
3. `src/peis/planning/conversation_engine.py` implements a fixed Local → ChatGPT → Local → ChatGPT sequence, then calls PlanningRuntime. Its final ChatGPT draft is placed in a request field that the draft generator does not consume.
4. `src/peis/planning/runtime.py` is a planning-specific facade that invokes the draft/recovery pipeline. It expects a prebuilt request and session snapshot; it does not create or verify those inputs.
5. `src/peis/orchestration/orchestrator.py` is an older, separate provider-calling orchestration path with a weaker local validator and its own direct model calls.
6. `src/peis/runtime/pipeline.py` is a typed pipeline for the internal deterministic record-building path. It is separate from the planning draft/adjudication pipeline and is not wired to the gateway route.

These are not six cooperating stages. They are parallel or partially overlapping paths. The API route currently selects the gateway path, not the full snapshot-bound Planning Control Plane.

### 1.2 Critical end-to-end break

The FastAPI route accepts an OpenAI-compatible request, extracts only the last user message, creates a GatewayOrchestrator, and returns its final text. It does not:
- normalize the request into the formal PlanningRequest;
- load or create a PlanningSessionSnapshot;
- resolve capability/policy/schema/prompt/corpus manifests;
- invoke the PlanningRuntime;
- persist the complete planning lifecycle;
- pass a validated plan through a validated-plan admission boundary;
- connect planning to the internal record pipeline or execution admission.

The gateway currently produces a constrained JSON-shaped response for its own narrow allow-list. That is not equivalent to a PEIS ValidatedPlanEnvelope or executable PlanRecord.

### 1.3 Overall status

**The Planning Control Plane is architecturally specified and partially implemented, but not operationally integrated end-to-end.** The current gateway can coordinate provider calls and return a constrained response. The planning pipeline can draft, validate, persist basic artifacts, and perform one adjudication pass when called directly with prebuilt dependencies. Neither fact proves that a normal Open WebUI request traverses the complete governed lifecycle.

No source code was modified and no tests were run for this assessment. Findings below are based on static inspection of current source, schemas, existing architecture documents, the governance lock register, and the listed historical conversation exports.

## 2. Historical architecture and user-facing environment

### 2.1 Open WebUI is the room; PEIS is the governed backend

The historical conversation explicitly corrected an earlier misunderstanding: PEIS is not the component that allows the user, local AI, and ChatGPT to share a conversation. Open WebUI is the shared interaction environment. PEIS is a governed subsystem integrated behind that environment.

The agreed integration direction is an OpenAI-compatible PEIS gateway that Open WebUI can call as its model backend. The architecture must not depend on undocumented message injection into an active Open WebUI chat, fake UI speakers, or a sidecar script that attempts to impersonate participants.

The supported interaction model is:

```text
User in Open WebUI
       |
       v
PEIS OpenAI-compatible Gateway
       |
       v
Canonical PEIS Planning Control Plane
       |
       +---- local model (bounded draft)
       |
       +---- ChatGPT (eligible adjudication only)
       |
       v
PEIS validation and artifact persistence
       |
       v
One response returned to Open WebUI
```

The gateway is an interface boundary. It must not become a second source of planning policy or a parallel validator.

### 2.2 Two orchestration layers are intentional

The historical Orchestrator conversation reached an important architectural correction. The existing `src/peis/runtime/orchestrator.py` was correctly identified as an internal deterministic artifact orchestrator, not an external model orchestrator.

The intended separation is:

| Layer | Canonical responsibility |
|---|---|
| External gateway/orchestration boundary | Accept OpenAI-compatible requests, coordinate provider calls under operation policy, and return one response |
| Internal PEIS deterministic runtime | Build governed PEIS records from typed, already-normalized inputs and enforce core invariants |

Keeping these two layers is not duplication. The duplication risk arises when additional modules independently implement model routing, planning validation, and orchestration without a clear owner or contract.

The historical direction was to retain the deterministic core orchestrator and add the gateway under `src/peis/runtime/gateway/`. It was not to replace the core orchestrator with model calls or create a permanent top-level relay script.

### 2.3 Local AI and ChatGPT roles

The planning-environment design distinguishes the normal planning path from the general multi-agent operating contract:

- **Local AI:** first-pass structured drafting and use of PEIS-provided retrieval/grounding context. It is not an authority source and cannot validate or execute its own output.
- **ChatGPT:** constrained reasoning/adjudication when the planning validator classifies a draft as eligible for escalation. It is not intended to be a constant first-pass babysitter for every ordinary planning request.
- **PEIS:** request/session binding, machine-readable action surface, policy and schema enforcement, validation, escalation eligibility, persistence, replay, and execution admission.
- **User:** retains final authority, can stop the process, and resolves conflicts that the governance contract reserves for user arbitration.

Lock 15 defines a bounded multi-agent operating contract and a turn budget. The planning-specific architecture defines an efficient exception path in which ChatGPT is invoked only under the applicable escalation conditions. These contracts must be composed by operation type; they must not be flattened into a universal fixed four-call sequence for every planning request.

## 3. Canonical end-to-end lifecycle

The following is the required logical flow. It describes the intended control plane, not a claim that the current repository executes this sequence today.

### Phase A — Request intake and normalization

1. Receive the complete supported request from Open WebUI or another client.
2. Preserve the original request/message context needed by the operation contract.
3. Classify the operation and determine its authority and retrieval requirements.
4. Normalize the user request into a versioned PlanningRequest containing at least:
   - request ID;
   - normalized objective;
   - explicit constraints;
   - relevant user instructions/parameters;
   - operation class;
   - planning-session snapshot reference.
5. Reject malformed, ambiguous, or authority-incomplete requests according to the relevant policy. Do not invent missing constraints or silently reinterpret intent.

The raw conversational request and normalized PlanningRequest must remain distinguishable and traceable. Normalization is not a model's declaration that it understood the user; it is a PEIS-controlled transformation with an explicit contract.

### Phase B — Startup context and session binding

Before any planning model is called, PEIS must resolve and verify:
- canonical plan/action schemas;
- immutable CapabilityInventorySnapshot;
- current policy snapshot;
- PromptPackManifest and immutable prompt components;
- model identity/revision or stable model hash;
- GroundingCorpusManifest and eligible curated example sets;
- required retrieval configuration and, where used, RetrievalSet;
- applicable execution configuration and other Lock 16 inputs.

PEIS then materializes or resolves a valid immutable PlanningSessionSnapshot and the applicable DeterminismEnvelope. Every downstream artifact must bind to this exact context.

No draft generation is allowed if required inputs are missing, stale, corrupt, contradictory, or unverifiable.

### Phase C — Retrieval and grounding assembly

Retrieval is a context-construction service, not an authority source.

PEIS selects only eligible, verified artifacts from the bound corpus. The selection must preserve:
- artifact type and authority/eligibility class;
- exact source artifact IDs;
- ranking/selection policy;
- selected ordering;
- retrieval parameters;
- corpus and embedding/model versions, where applicable.

The result is a typed grounding package. It contains the machine-readable allowed action surface and schema/policy constraints as governing inputs, while validated examples, failures, and corrections are explicitly subordinate instructional material.

The exact selected RetrievalSet must be persisted or otherwise content-addressed and bound into the determinism context when retrieval affects generation.

### Phase D — Local draft generation

The local model receives a deterministic rendering of:
- role/output contract;
- schemas and machine-readable allowed action surface;
- approved policy constraints;
- normalized request;
- minimal relevant curated examples;
- session and provenance identifiers.

The local model returns untrusted raw output. It cannot:
- introduce capabilities;
- change the user's objective;
- modify the snapshot or policy;
- assert its own validity;
- execute actions;
- promote artifacts or grant authority.

The exact raw output must remain available as evidence for validation and, where applicable, failure/adjudication records.

### Phase E — Deterministic validation and repair

PEIS parses and validates against the exact bound schemas, capability inventory, policy, and session context.

The required outcome taxonomy is:
- `VALID`: draft passes without repair;
- `REPAIRED_VALID`: deterministic, permitted, semantics-preserving repair produces a valid plan;
- `ESCALATE_CHATGPT`: failure is eligible for the single constrained adjudication attempt;
- `HARD_FAIL`: structural, authority, policy, missing-context, integrity, or other non-adjudicable failure; stop the operation.

The taxonomy must be implemented as an explicit classification policy, not inferred from a broad `INVALID` result or a text search through error messages.

Permitted deterministic repair must be bounded and recorded. It cannot silently change intent, weaken policy, create capabilities, or transform a hard failure into an escalation.

### Phase F — Single-pass adjudication, only when eligible

For an `ESCALATE_CHATGPT` result:
1. persist the original PlanningFailureCase;
2. retain its exact returned artifact ID;
3. construct a complete immutable escalation payload referencing that failure;
4. include the original request, original raw draft, normalized output, validation report, snapshot, determinism context, and permitted grounding references;
5. invoke the adjudicator exactly once;
6. accept only strict plan JSON;
7. run the result through the same PEIS validator and bound session context.

The adjudicator must not fetch external data, infer missing context, modify the snapshot, introduce capabilities, or override policy/authority. If the output fails revalidation, the operation hard-fails. No retries or repair loops are allowed.

### Phase G — Validated-plan materialization and persistence

A successful planning outcome must produce a complete, immutable ValidatedPlanEnvelope, not just a plan dictionary. It must bind:
- normalized PlanningRequest;
- accepted plan;
- ValidationReport and any repair/correction lineage;
- PlanningSessionSnapshot;
- authority and evidence bindings;
- policy, capability, schema, prompt, model, and retrieval references;
- determinism context;
- source draft/failure/correction references where applicable.

Persistence must be schema-validated, immutable, atomic, and integrity-checked. A validated plan must not be reported as durably available or retrieval-eligible until persistence succeeds and the stored artifact is verified.

### Phase H — Separate execution admission

Planning success is not permission to execute.

Execution admission independently verifies:
- ValidatedPlanEnvelope identity and integrity;
- original session and capability snapshot resolution;
- plan-to-PlanRecord conversion under a tested contract;
- current policy/authority/evidence bindings;
- current stop/HALT/conflict state;
- capability implementation compatibility;
- current explicit human approval where required.

Only then may the controlled execution registry dispatch the capability handler. Execution results are separate persisted artifacts.

### Phase I — Response, continuity, and replay

The gateway returns one supported assistant response to Open WebUI. The response should distinguish:
- a validated plan;
- a plan that requires user action/approval;
- an escalation or conflict requiring user arbitration;
- a hard failure/HALT;
- a persistence failure;
- an execution result, if execution was separately authorized and requested.

The durable continuity mechanism is the artifact set and its immutable references—not the Open WebUI transcript or in-memory conversation log. A later session must reconstruct its planning context from persisted, versioned artifacts.

## 4. Current repository topology and module responsibilities

### 4.1 Internal deterministic runtime

**`src/peis/runtime/orchestrator.py`**

This module is the internal deterministic record builder. It accepts typed OrchestrationInputs and builds DecisionRecord, EvaluationRecord, and PlanRecord. It does not accept natural-language user messages, call models, expose an API, or implement the planning draft/recovery pipeline.

**`src/peis/runtime/pipeline.py`**

This module defines PipelineRequest/PipelineResult and calls the internal orchestrator. It expects already-typed authority, evidence, determinism, stop-state, and plan-step inputs. It is not the natural-language request normalizer and is not wired into the gateway request route inspected here.

These modules are legitimate core components and should not be repurposed as LLM coordinators.

### 4.2 External gateway

**`src/peis/runtime/gateway/api.py`**

The FastAPI route:
- parses a limited OpenAI-compatible request shape;
- extracts only the last user message;
- creates a GatewayOrchestrator during request handling;
- invokes `run(user_message)`;
- returns a single assistant completion response.

It does not call PlanningRuntime or the planning artifact pipeline.

**`src/peis/runtime/gateway/orchestrator.py`**

This module coordinates Ollama and OpenAI calls. It:
- uses a hard-coded `run_pytest` allow-list;
- constructs local and OpenAI prompts in code;
- validates a narrow JSON plan shape locally;
- may short-circuit the exact phrase `run test suite` to a canonical output;
- applies configured model-turn limits;
- returns a GatewayResult containing final output and turn counts.

It does not resolve a PlanningSessionSnapshot, CapabilityInventorySnapshot, policy snapshot, manifest-backed prompt pack, or RetrievalSet. It does not call PlanningRuntime. Its own plan check is not the PEIS planning validator.

The exact-phrase short-circuit is a gateway convenience behavior, not proof of a validated PEIS plan. It bypasses both model calls and the full planning pipeline.

**`src/peis/runtime/gateway/schemas.py`**

This defines request/response dataclasses. The request retains a list of messages but `get_last_user_message()` returns only the latest user message. The API therefore discards prior conversational context from the planning input. Response IDs and timestamps are generated dynamically, and token usage is hard-coded to zero rather than measured.

**`src/peis/runtime/gateway/config.py`**

This defines provider endpoints/models, timeouts, turn budgets, and configuration flags for approval, cancellation, strict JSON, pipeline execution, run persistence, and prompt logging. The inspected API and GatewayOrchestrator do not demonstrate that all of these declared controls are wired into request handling. Configuration fields are not proof of enforcement.

### 4.3 Planning runtime and pipeline

**`src/peis/planning/runtime.py`**

PlanningRuntime accepts a prebuilt PlanningRequest dictionary, a prebuilt session snapshot dictionary, provider callables, and an ArtifactStore. It checks only that the request/snapshot are dictionaries, that the objective exists, and that a determinism_envelope key exists. It then invokes run_recovery_pipeline.

It does not:
- normalize a raw user request;
- create a session snapshot;
- resolve or validate the referenced snapshot artifacts;
- resolve the capability snapshot;
- classify operation authority/retrieval needs;
- load verified manifests;
- build the deterministic grounding package.

The class docstring calls it the external interface, but the actual gateway API does not call it.

**`src/peis/planning/draft.py`**

This module extracts the objective, queries PlanningRetrieval, reads the prompt-pack version string, builds a prompt, invokes the local model, and returns raw output. It does not consume the full bound capability/policy/schema/model/corpus artifacts. It does not use a manifest-backed prompt pack.

**`src/peis/planning/prompt_pack.py`**

The prompt builder inserts a prompt version label and hard-coded role/output instructions. It hard-codes action types:
- `run_pytest`;
- `identify_next_task`;
- `summarize_current_blocker`;
- `review_repo_state`.

This list is not derived from the session-bound capability inventory and can drift from the actual registry. The builder interpolates Python representations of grounding dictionaries/lists rather than a fully specified canonical machine-readable package.

**`src/peis/planning/validate.py`**

The validator returns only `VALID`, `REPAIRED_VALID`, or `INVALID`. It performs JSON extraction, basic structural checks, and calls the contracts helper for allowed action types. It does not implement the four-way classification policy.

**`src/peis/planning/pipeline.py`**

This module generates a local draft, validates it, and persists either a validated-plan dictionary or a failure-case dictionary. It does not adjudicate. On every `INVALID` result it marks escalation as required. It does not distinguish an escalation-eligible failure from a hard failure.

The successful write's returned validated-plan ID is discarded. The failure write's returned failure-case ID is also discarded. The returned pipeline result therefore does not preserve the durable IDs needed by later stages.

**`src/peis/planning/recover.py`**

This module performs one adjudication pass after the draft pipeline marks escalation required, revalidates the output, and persists a correction and validated-plan artifact when successful. It hard-fails in its return value if adjudicated output remains invalid.

The recovery function passes `failure_case_id=None` to the escalation builder. It therefore cannot establish the required link to the failure artifact already written by the draft pipeline. The invalid adjudicated result is returned as a hard failure, but the inspected code does not persist a complete post-adjudication failure/HALT artifact.

**`src/peis/planning/escalation.py` and `adjudicate.py`**

These define a structured escalation payload and a thin adjudicator invocation interface. The escalation builder can accept a failure ID, but the current recovery pipeline supplies null. The thin adjudicate wrapper defines a callable boundary; it does not itself establish that the real provider is wired through the gateway or that the complete Lock 20 contract is enforced.

**`src/peis/planning/artifact_store.py` and `retrieval.py`**

These provide first-pass JSON writes/reads and deterministic-in-a-limited-sense selection. They do not yet provide the full schema-validated, immutable, lineage-preserving, manifest-bound persistence/retrieval contract. Specific defects are documented in the related persistence/retrieval assessment and summarized below.

### 4.4 Other orchestration paths

**`src/peis/planning/conversation_engine.py`**

This module unconditionally performs Local → ChatGPT → Local → ChatGPT, then calls PlanningRuntime. The output from the final ChatGPT call is put in a `chatgpt_draft` key. The planning draft generator reads only `planning_request.objective` and does not consume `chatgpt_draft`. Therefore, the four conversation-engine model outputs do not become the draft that the runtime validates; the runtime invokes its own local model again.

This path both conflicts with the planning exception-path design and contains a concrete disconnected-dataflow defect. It is not the canonical adjudication path.

**`src/peis/orchestration/orchestrator.py`**

This is another provider-calling orchestration implementation. It directly calls Ollama and OpenAI, contains its own JSON-only validation function, builds a simplified escalation payload, and returns a small typed-dictionary result. Its validator only checks JSON parsing and presence of a steps field; it does not use the full planning validator, snapshot binding, capability inventory, policy, evidence, or determinism contract.

The historical architecture discussion identified this as a parallel orchestration track to be reconciled, not a second authority path.

**`src/peis/runtime/gateway/orchestrator.py`**

This is the external gateway-level coordinator that the later historical architecture selected as the correct home for Open WebUI-facing model coordination. It should be the single external provider-coordination boundary after integration, not an independent planner that bypasses PlanningRuntime.

## 5. Request normalization and conversation-context gaps

The current API accepts a messages array but extracts only the last user message. System and assistant messages, previous user turns, and any relevant conversation context are not forwarded to the gateway orchestrator.

The planning runtime expects a dictionary containing `objective`, but the gateway produces a raw string. The internal runtime pipeline expects a typed PipelineRequest containing subject, authority, evidence, determinism, stop decision, summaries, and steps. These request contracts are not connected by a canonical normalization layer.

There is no inspected canonical PlanningRequest schema/model or normalizer that maps the gateway request into the planning request while preserving:
- original message/request identity;
- conversation context allowed by policy;
- objective and explicit constraints;
- operation class and authority requirements;
- user control/cancellation state;
- session snapshot reference;
- evidence and policy context.

This is a major architectural gap. It is not safe to fill the gap by simply taking the latest string and assuming it is a complete request.

The correct design should define one versioned PlanningRequest contract and an explicit adapter from the OpenAI-compatible gateway request. It must preserve the original request as provenance while ensuring that only the normalized, validated request enters the planning pipeline.

## 6. Validation, escalation, and adjudication conformance

### 6.1 Four-way taxonomy is not implemented

The validator currently has three constants:
- `VALID`;
- `REPAIRED_VALID`;
- `INVALID`.

The pipeline treats every `INVALID` as escalation-required. This is inconsistent with the historical requirement to distinguish `ESCALATE_CHATGPT` from `HARD_FAIL`.

Examples of conditions that must not be sent to adjudication as though they were ordinary repair cases include:
- missing or unverifiable session/capability/policy artifacts;
- schema or determinism integrity failures;
- policy/authority violations;
- HALT or unresolved conflict states;
- missing required evidence or unavailable authoritative sources.

The exact error-to-classification mapping must be governed by the validator contract and Lock 11 retrieval behavior. It must not be guessed from substring checks.

### 6.2 Single-pass adjudication is partly implemented

The recovery pipeline invokes `adjudicate_fn` once and revalidates the result. It does not contain an explicit retry loop. This is aligned with Lock 20 at the narrow call-count level.

However, the full contract is not demonstrated because:
- escalation eligibility is not separated from hard failure;
- the failure artifact ID is discarded and then passed as null;
- the escalation payload does not prove complete verified context;
- the actual provider integration is not wired through the gateway route;
- the invalid adjudicated result is not shown persisted as a complete failure/HALT record;
- no planning-specific tests establish exactly-one-attempt behavior across all failure paths.

### 6.3 ConversationEngine is not the adjudication implementation

The fixed four-turn ConversationEngine should not be conflated with the one-pass planning adjudicator. The former always calls both agents twice; the latter calls ChatGPT only after PEIS has classified a draft as escalation-eligible.

If the general Lock 15 multi-agent cycle is needed for an operation, it must be selected explicitly by operation policy, with turn budgets and user-arbitration rules enforced. It must not silently replace the planning-specific exception path.

## 7. Artifact persistence and lineage conformance

The repository has a basic planning ArtifactStore, but the complete lifecycle has several known breaks:

1. The draft pipeline discards the ID returned by `write_failure_case`.
2. The recovery pipeline therefore supplies `failure_case_id=None` to the escalation payload.
3. The correction case can be persisted with `original_failure_id: null`, breaking required failure-to-correction lineage.
4. The successful draft path discards the ID returned by `write_validated_plan`.
5. The artifact store checks only a small list of required fields, not full versioned JSON Schemas.
6. The store mutates caller-owned payload dictionaries by adding IDs/timestamps.
7. Writes go directly to the final file and can overwrite existing content; atomic publication and same-ID/different-content collision rejection are not demonstrated.
8. Read methods list whole directories without explicit stable ordering, read-by-ID, typed reference resolution, or integrity verification.
9. Retrieval compaction maps failure `raw_output` from `normalized_output`, losing original raw evidence.
10. Retrieval compaction expects correction plan content under `validation_result.plan`, while the correction writer stores a separate `corrected_output` field.
11. Retrieval selection does not enforce curated eligibility or a verified corpus manifest.
12. The selected retrieval set is not persisted as a versioned manifest with exact IDs, order, ranking policy, and parameters.
13. The prompt pack is a Python builder with a version label, not a verified immutable manifest-backed bundle.
14. A persistence failure after validation is not represented as a separate durable planning outcome.

These are not reasons to discard the existing components. They are the concrete work required to turn the current first-pass implementation into the historical immutable artifact lifecycle.

## 8. Gateway and frontend integration conformance

### 8.1 What exists

The repository has:
- a FastAPI application;
- `/health` and `/v1/models` routes;
- `/v1/chat/completions`;
- request/response dataclasses;
- Ollama and OpenAI provider adapters;
- configurable provider/model endpoints and turn budgets;
- a GatewayOrchestrator that returns a single assistant response.

This is meaningful gateway infrastructure.

### 8.2 What the route does not yet prove

The current `/v1/chat/completions` route does not demonstrate:
- full message-history handling;
- PlanningRequest normalization;
- session snapshot creation/resolution;
- planning runtime invocation;
- full validation taxonomy;
- failure/correction/escalation persistence;
- conflict/HALT integration;
- cancellation propagation;
- durable gateway run persistence;
- approval gating;
- validated-plan conversion/admission;
- execution dispatch.

The config includes flags for approval, cancellation, pipeline execution, gateway-run persistence, and prompt logging. The inspected route and GatewayOrchestrator do not demonstrate these controls being enforced as part of the end-to-end path. A declared configuration option is not an implemented control.

The API response factory also uses random response IDs, wall-clock timestamps, and zero-valued placeholder token usage. These may be acceptable transport metadata for an OpenAI-compatible response, but they must not be confused with PEIS artifact identity or determinism evidence.

### 8.3 Gateway must not become a second validator

The gateway's narrow JSON check currently accepts only `run_pytest` and a small plan shape. It is not equivalent to PEIS's authoritative planning validator.

The final architecture should have one authoritative validator and one capability authority surface. The gateway may perform transport/schema checks on the API request and response, but it must route the planning operation through the canonical Planning Control Plane.

## 9. Conflict, cancellation, stop, and HALT integration

The historical locks require bounded agent interaction, user stop behavior, formal conflict representation, and post-HALT restrictions.

The inspected gateway path enforces configured model turn counts, but the end-to-end route does not demonstrate cancellation propagation or durable conflict/HALT integration. The ConversationEngine checks a `stop` flag only once at the beginning of the call; it does not check between agent calls or persist a stop/HALT artifact. The gateway API does not pass a user-control object to the conversation engine or planning runtime.

The final control plane must:
- check cancellation/stop at defined orchestration boundaries and before further provider calls;
- stop immediately when the user requests stop;
- persist required conflict/HALT records under the applicable locks;
- never automatically resolve unresolved agent disagreement;
- require user arbitration for conflicts reserved to the user;
- prohibit authoritative progression during HALT;
- recover only through explicit user intervention and a new evaluation context;
- avoid interpreting provider failure or timeout as permission to use a weaker fallback.

A turn budget is necessary but is not a substitute for these controls.

## 10. Architecture conformance matrix

| Requirement | Historical design | Current repository finding |
|---|---|---|
| Open WebUI as user-facing room | Explicit | Gateway exists; external configuration/runtime use not verified here |
| PEIS OpenAI-compatible endpoint | Explicit | FastAPI route exists |
| One canonical external entry point | Required | API enters GatewayOrchestrator only; full planning runtime bypassed |
| Preserve complete request context | Required | API extracts only last user message |
| Normalize PlanningRequest | Required | No canonical normalizer found |
| Materialize immutable session snapshot before model call | Required | PlanningRuntime accepts caller-supplied dict; gateway does not build/load one |
| Resolve capability/policy/schema/prompt/corpus references | Required | Not demonstrated end-to-end |
| Local model drafts within bound context | Required | Gateway local prompt uses hard-coded action; planning draft path uses incomplete prompt |
| One authoritative validator | Required | Multiple narrow validators exist; gateway and legacy orchestrator have their own checks |
| Four-way validation taxonomy | Required | Only three-state validator; INVALID always escalates |
| ChatGPT only on eligible planning escalation | Required for planning path | Gateway calls OpenAI as routine second turn; ConversationEngine always calls ChatGPT twice |
| Exactly one adjudication attempt | Lock 20 | Recovery path makes one call, but full eligibility/lineage/tests incomplete |
| Persist failure ID into escalation/correction | Required | Failure ID discarded; escalation receives null |
| Persist validated artifact ID in normal success path | Required | ID discarded by draft pipeline |
| Immutable schema-validated artifacts | Required | Basic JSON store; no full schema/atomic/collision/read verification |
| Manifest-backed prompt pack | Required | Version label and hard-coded Python prompt |
| Versioned curated corpus/retrieval set | Required | Basic retrieval over all stored artifacts |
| One canonical PEIS runtime record pipeline | Required | Internal typed pipeline exists but is disconnected from planning gateway |
| Validated-plan admission before execution | Required | Not demonstrated in gateway/planning connection |
| Stop/cancel/conflict/HALT integration | Required | Partial/isolated controls; no complete route enforcement |
| Deterministic fake-provider end-to-end tests | Required | No planning/gateway test modules found in inspected test directory |

## 11. Orchestration ownership and intended final module map

The goal is to reconcile existing modules, not to create another orchestrator.

| Existing module | Intended disposition |
|---|---|
| `src/peis/runtime/orchestrator.py` | Retain as the internal deterministic record orchestrator |
| `src/peis/runtime/pipeline.py` | Retain as the typed internal record pipeline; define its relationship to validated-plan admission |
| `src/peis/runtime/gateway/api.py` | Retain as external API transport boundary |
| `src/peis/runtime/gateway/orchestrator.py` | Retain as external provider-coordination boundary, but route planning through the canonical PlanningRuntime |
| `src/peis/runtime/providers/*` | Retain as provider adapters; inject them into canonical runtime services |
| `src/peis/planning/runtime.py` | Retain planning facade, but make it the actual planning control-plane service behind the gateway after it owns/validates request and snapshot inputs |
| `src/peis/planning/pipeline.py` | Retain local draft + validation stage; implement taxonomy and preserve artifact IDs |
| `src/peis/planning/recover.py` | Retain bounded single-pass adjudication/revalidation stage; require persisted failure ID and eligible status |
| `src/peis/planning/conversation_engine.py` | Do not treat as canonical planning route; reconcile or retire only through a deliberate change after its historical Lock 15 role is mapped |
| `src/peis/orchestration/orchestrator.py` | Treat as a separate legacy/overlapping path requiring explicit disposition; do not extend as a competing authority path |
| Top-level relay scripts / UI message injection experiments | Non-authoritative exploratory residue; not the final architecture |

The module ownership map above is a target for controlled reconciliation. It is not authorization to delete or move files immediately. Existing tests, imports, launch scripts, and deployment configuration must be traced before any removal.

## 12. Required implementation sequence

The following order respects dependencies and avoids creating another parallel track.

### Stage 1 — Establish the canonical request and orchestration contracts

1. Define the versioned PlanningRequest schema/model and request-normalization contract.
2. Define the gateway-to-PlanningRuntime adapter and preserve complete permitted conversation/request context.
3. Define operation-class routing: planning adjudication path versus general multi-agent Lock 15 interaction.
4. Document the exact ownership and call graph for gateway, planning runtime, and internal deterministic record pipeline.
5. Identify all callers/imports of ConversationEngine and `src/peis/orchestration/orchestrator.py`; decide their governed disposition without deleting them prematurely.

### Stage 2 — Complete immutable startup context

6. Implement CapabilityInventorySnapshot and its startup lifecycle.
7. Implement policy/schema/prompt/corpus manifest resolution and integrity verification.
8. Resolve PlanningSessionSnapshot versus DeterminismEnvelope composition.
9. Make session creation fail closed when any required binding is absent or unverifiable.
10. Ensure the gateway cannot invoke a model before valid session binding.

### Stage 3 — Complete grounding and drafting

11. Replace hard-coded action lists with the verified session-bound capability inventory.
12. Implement manifest-backed PromptPack and deterministic prompt rendering.
13. Implement verified GroundingCorpusManifest and curated example-set manifests.
14. Implement deterministic, eligibility-filtered retrieval and persist the RetrievalSet identity.
15. Bind exact retrieval and prompt inputs into the evaluation determinism context.

### Stage 4 — Complete validation and adjudication

16. Implement the four-way validator result taxonomy and explicit classification rules.
17. Define bounded deterministic repair categories and record every transformation.
18. Make HARD_FAIL stop before adjudication.
19. Persist PlanningFailureCase and preserve the returned failure ID.
20. Build a complete escalation payload with the exact failure ID and immutable context.
21. Invoke ChatGPT exactly once only for ESCALATE_CHATGPT.
22. Revalidate adjudicated output through the same authoritative validator.
23. Persist correction lineage and a complete failure/HALT outcome if adjudication fails.

### Stage 5 — Complete artifacts and internal admission

24. Implement strict schemas for ValidationReport, ValidatedPlanEnvelope, PlanningFailureCase, PlanningCorrectionCase, PlanningEscalationPayload, and any other required artifacts.
25. Harden ArtifactStore with immutable writes, collision rejection, atomic publication, deterministic reads, read-by-ID, and integrity verification.
26. Preserve validated-plan IDs in every successful return path.
27. Define and test the conversion from ValidatedPlanEnvelope to canonical PlanRecord.
28. Route the admitted PlanRecord into the existing internal runtime/execution path only after authority, evidence, policy, capability, approval, and stop-state checks.

### Stage 6 — Integrate gateway and user controls

29. Wire `/v1/chat/completions` to the canonical Planning Control Plane.
30. Ensure the gateway does not run a competing narrow validator or bypass PEIS planning.
31. Wire cancellation, approval, prompt logging policy, and run persistence flags to actual enforcement—or remove unused configuration only through a documented decision.
32. Integrate Lock 15 turn budgets and Lock 18 user arbitration where applicable.
33. Integrate HALT and user stop behavior at every relevant orchestration boundary.
34. Return one accurate assistant response to Open WebUI, distinguishing plan validation, escalation, conflict, HALT, persistence failure, and execution outcome.

### Stage 7 — Prove the actual system end-to-end

35. Add deterministic fake-provider tests for the canonical request → session → retrieval → draft → validation path.
36. Test VALID and REPAIRED_VALID paths without ChatGPT calls.
37. Test ESCALATE_CHATGPT with exactly one adjudication call and mandatory revalidation.
38. Test HARD_FAIL with zero adjudicator calls and no downstream progression.
39. Test failure/correction/validated-plan artifact IDs and lineage.
40. Test missing/corrupt snapshots, registry drift, unavailable retrieval sources, and persistence failures.
41. Test stop, cancellation, conflict, and HALT behavior during provider orchestration.
42. Test gateway request/response behavior through the actual OpenAI-compatible route.
43. Test validated-plan admission and the internal runtime boundary using controlled handlers.
44. Run integration tests against the configured Open WebUI/provider environment only after deterministic unit and service-boundary tests pass.

## 13. Required end-to-end test scenarios

| Scenario | Expected behavior |
|---|---|
| Valid local draft | One local call; PEIS validates; validated artifact persisted; no ChatGPT call |
| Permitted deterministic repair | One local call; repair recorded; validated artifact persisted; no ChatGPT call |
| Escalation-eligible defect | Failure persisted; failure ID included in escalation; one ChatGPT call; output revalidated |
| Adjudicator returns valid plan | Correction links to original failure; validated plan persisted with complete lineage |
| Adjudicator returns invalid plan | Hard failure; no retry; failure/HALT outcome persisted as required; no execution |
| Structural/schema/integrity failure | HARD_FAIL; no adjudicator call; no downstream progression |
| Missing capability snapshot | Fail closed before local model invocation |
| Empty valid capability inventory | No action can pass; never interpreted as unrestricted |
| Capability registry drift | Active session becomes stale; no silent refresh |
| Retrieval source unavailable in authoritative flow | Lock 11 HARD_FAIL and retrieval-failure artifact |
| Retrieval unavailable in supporting flow | Restricted response only if operation policy allows; incompleteness declared |
| Artifact store unavailable after validation | Do not claim durable validated result or retrieval eligibility |
| User stop between provider calls | No subsequent provider call; state/stop behavior follows applicable lock |
| Unresolved agent conflict | Persist conflict and require user arbitration |
| HALT already active | No authoritative planning or execution progression |
| OpenAI-compatible gateway request | Full request reaches canonical control plane; not a gateway-only narrow planner |
| Validated plan admission | Only verified envelope converts to PlanRecord; execution separately checks authority and compatibility |

## 14. Decisions and scope boundaries not to silently invent

The following matters need explicit governance decisions where the recovered material does not provide a final field-level contract:
1. Exact PlanningRequest field schema and versioning.
2. Exact operation-class taxonomy and mapping between general Lock 15 multi-agent interaction and planning-specific adjudication.
3. Exact mapping from each validator error category to ESCALATE_CHATGPT versus HARD_FAIL.
4. Exact representation of original Open WebUI conversation context and which message roles are retained for each operation.
5. Exact relationship between PlanningSessionSnapshot and DeterminismEnvelope.
6. Exact schema and persistence policy for provider-call/run audit records.
7. Exact gateway approval semantics and how approval relates to plan/step/capability authorization.
8. Exact validated-plan-to-PlanRecord conversion contract.
9. Exact relationship between planning runtime artifacts and internal EvaluationRecord/DecisionRecord/PlanRecord creation.
10. Whether ConversationEngine remains as a distinct Lock 15 interaction service or is replaced by an operation-policy-driven service.
11. Final disposition of `src/peis/orchestration/orchestrator.py` and any legacy launch/integration scripts.
12. Whether gateway token usage is measured, omitted, or represented as unavailable rather than zero.
13. Exact streaming and cancellation behavior supported by the gateway API.

The existing historical locks remain binding where explicitly finalized. This assessment does not reinterpret them or promote unresolved implementation suggestions into new locks.

## 15. Final conclusion

PEIS has the major building blocks of a governed planning system, but its current runtime topology is fragmented.

The most important gap is not another missing model call. It is the absence of one canonical path that owns the entire transition from user request to verified planning context, bounded model drafting, PEIS validation, eligible adjudication, immutable artifact persistence, and validated-plan admission.

The gateway currently stops short of that path. The planning runtime is not wired into the gateway and does not create or verify its own session context. The ConversationEngine executes a fixed multi-agent sequence whose final ChatGPT output is not consumed by the subsequent draft generator. The legacy orchestration module implements another weaker path. The internal deterministic runtime pipeline is real and should remain distinct, but the planning result is not yet connected to it through a complete validated-plan admission boundary.

The correct next move is therefore **not** to create another orchestrator or rewrite the existing core. It is to establish the canonical request/control-plane contract, complete immutable session binding, and wire the existing gateway to the existing planning runtime. Then finish the validator taxonomy, failure lineage, artifact integrity, and admission boundary before declaring the system end-to-end operational.

**Current status:** architecture specified; core record orchestration present; gateway/provider infrastructure present; planning draft/recovery components present; full end-to-end control-plane integration not demonstrated.

**Verification limits:** source and historical exports were inspected statically. No tests were executed, no live provider calls were made, no Open WebUI deployment was exercised, and no source code was modified.

---

**End of Planning Control Plane and End-to-End Orchestration Conformance Assessment.**
