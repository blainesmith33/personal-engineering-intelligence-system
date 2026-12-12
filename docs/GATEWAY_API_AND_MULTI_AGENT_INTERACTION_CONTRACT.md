# PEIS — Gateway API and Multi-Agent Interaction Contract

**Document class:** Recovered API requirements and interface-conformance specification  
**Version:** 1.0  
**Status:** Historical requirements recovered; proposed interface contract documented; unresolved product/interface decisions explicitly marked  
**Scope:** Open WebUI integration, PEIS gateway, provider adapters, multi-agent turn sequencing, user-visible interaction, cancellation, approval, and response delivery  
**Primary sources:**
- `extracted_chats/Orchestrator for Multi-Agent Interaction_69cecc12-d290-83e8-b2fb-c33bdd7e739f.md`
- `docs/PLANNING_CONTROL_PLANE_ARCHITECTURE.md`
- `docs/MULTI_AGENT_OPERATING_AND_CONFLICT_RESOLUTION_CONTRACT.md`
- Current source under `src/peis/runtime/gateway/`, `src/peis/runtime/providers/`, and `src/peis/planning/conversation_engine.py`

---

## 1. Purpose

This document consolidates the historical gateway requirements and the later correction to the intended user experience.

The gateway is an integration boundary, not the PEIS planning authority and not the user's chat room. It connects supported clients to the appropriate PEIS runtime services and provider adapters while preserving the authority contracts.

The user's intended experience is not merely a hidden sequence of model calls whose outputs are collapsed into one answer. The clarified requirement is:

> Two distinct AI agents communicate with the user and with each other, with real turn-taking and the ability for the user to interrupt or steer the exchange.

The gateway and UI integration must preserve that experience without granting either agent authority to validate, authorize, or execute PEIS actions.

This document distinguishes:

- **Recovered binding requirements:** decisions explicitly accepted or locked in the historical conversations.
- **Current implementation facts:** behavior visible in the repository source inspected for this document.
- **Proposed interface design:** a concrete direction for satisfying the requirements where the historical conversations did not finalize transport details or endpoint schemas.

No proposed transport or endpoint becomes a historical lock merely by appearing here.

## 2. Architectural boundaries

### 2.1 Open WebUI — interaction environment

Open WebUI is the initial user-facing environment. It owns the chat interface and presentation of conversation messages.

It is not the authority for:

- PEIS policy;
- capability legality;
- planning validation;
- execution authorization;
- artifact identity or persistence;
- stop-state/HALT enforcement.

The historical design already distinguishes the user's shared Open WebUI environment from PEIS. PEIS is a governed subsystem that may be reached from the environment; it is not the component that creates the shared room or makes two model identities appear in it.

### 2.2 PEIS Gateway — integration boundary

The gateway is responsible for:

- accepting supported client requests;
- validating request envelopes;
- assigning and tracking run/conversation identifiers;
- routing to the correct PEIS runtime service;
- coordinating provider calls under the applicable operation policy;
- enforcing turn budgets, timeouts, cancellation, and approval gates;
- relaying agent messages/events to the client where the interaction mode supports them;
- returning normalized results and explicit errors.

The gateway must not duplicate planning validation, policy, capability, artifact, or execution authority already owned by PEIS services.

### 2.3 Runtime orchestration — coordination policy

Runtime orchestration determines:

- which operation is being performed;
- whether the request is a normal conversation or a governed planning request;
- which agents are required and in what order;
- which prior messages are supplied to each agent;
- when a turn budget is exhausted;
- when user input, approval, cancellation, conflict arbitration, or PEIS validation is required.

It must not treat a provider response as an authoritative decision.

### 2.4 Provider adapters — model transport

Provider adapters encapsulate provider-specific request and response formats. They do not own the conversation state machine or PEIS policy.

### 2.5 PEIS planning/control plane — validation and authority

Planning requests must reach the canonical Planning Control Plane. Model outputs remain untrusted candidates. The planning runtime owns snapshot binding, grounding, validation, deterministic repair, escalation, artifact creation, and the transition to separately authorized execution.

A gateway-only JSON shape check is not equivalent to PEIS plan validation.

## 3. Two interaction modes must remain distinct

The historical corpus contains two valid but different workflows. They must not be conflated.

### 3.1 Governed planning mode

Used when the user asks PEIS to create or evaluate an actionable plan.

The planning path is governed by the Planning Control Plane and its operation-specific policy. The planning-environment design defines the efficient default as:

1. Normalize the request and bind a valid immutable PlanningSessionSnapshot.
2. Ask Local AI for a bounded, untrusted draft.
3. Run PEIS schema/capability/policy validation and permitted deterministic repair.
4. Invoke ChatGPT only when the defined escalation/adjudication conditions require it.
5. Revalidate any ChatGPT result through PEIS.
6. Emit a ValidatedPlanEnvelope only after validation succeeds.
7. Require the separate execution authorization path before dispatch.

This path must not run four conversational turns merely to imitate the general multi-agent conversation pattern.

### 3.2 Interactive multi-agent conversation mode

Used when the user wants the two agents to converse with the user and each other.

The historical Lock 15 default turn cycle is:

1. Local AI turn 1.
2. ChatGPT turn 1, with the user request and Local AI output.
3. Local AI turn 2, with the conversation so far.
4. ChatGPT turn 2, with the conversation so far.
5. Stop at the turn budget or an earlier control/terminal condition.

The sequence is bounded at no more than two turns per agent per cycle. The cycle does not have to consume every available turn. The user may intervene, redirect, approve, reject, or stop the run.

Each agent produces a distinct message with its own identity and metadata. Messages must not be collapsed into one synthetic answer and represented as if the user had seen a real multi-agent exchange.

The interaction mode does not itself authorize planning or execution. If the conversation produces a proposed PEIS action, that proposal must be submitted to the governed planning/validation path.

## 4. User-visible interaction requirement

### 4.1 Binding user experience requirement

The later correction in the historical orchestrator conversation explicitly rejected these as equivalent substitutes:

- one assistant message pretending to contain two voices;
- multiple hidden provider calls collapsed into one assistant response;
- a rigid JSON plan returned for an ordinary conversational request.

The clarified target requires:

- distinct Local AI and ChatGPT identities;
- distinct, separately visible messages;
- actual turn-taking;
- each agent receiving the relevant prior conversation context;
- each agent being able to respond to the other agent's preceding message;
- the user seeing the exchange as it progresses;
- the user being able to interrupt, redirect, and steer the active run;
- explicit user approval where a configured policy requires it.

A single final response from a standard OpenAI-compatible completion endpoint does not satisfy this user experience by itself.

### 4.2 Open WebUI integration constraint

The historical conversation identified a limitation in native Open WebUI behavior: a conventional model request produces one assistant response and does not automatically provide a true multi-speaker orchestration surface.

The historical correction concluded that the desired multi-agent experience requires a supported UI/backend extension or a separate interaction surface designed for multiple agent messages.

The implementation must not pretend that a single assistant response is equivalent to separate speakers.

The historical conversation also prohibited relying on undocumented Open WebUI chat-state APIs, injecting/replaying messages into existing chats through unsupported mechanisms, or simulating agent speakers by fabricating UI messages.

Any extension must use a documented/supported integration mechanism or a separately controlled PEIS interaction client. The exact supported extension mechanism must be verified against the deployed Open WebUI version before implementation.

### 4.3 Compatibility mode versus intended interaction mode

The existing OpenAI-compatible endpoint may remain useful for ordinary single-response clients and compatibility testing.

It must be named and documented as a compatibility mode. It is not the implementation of the user's full visible multi-agent interaction requirement.

The intended multi-agent interface needs a message/event-oriented contract capable of representing separate agent messages and user control events.

## 5. Gateway HTTP interface

The following is the proposed interface contract. It is not represented as already implemented or historically locked endpoint syntax.

### 5.1 Existing compatibility endpoints

The repository currently exposes:

| Method | Path | Current purpose |
|---|---|---|
| GET | `/health` | Basic service health |
| GET | `/v1/models` | Advertise the PEIS gateway model |
| POST | `/v1/chat/completions` | OpenAI-compatible single-response request |

The current chat completion endpoint accepts a message list, extracts the last user message, runs the synchronous gateway orchestrator, and returns one assistant completion response.

That path is a compatibility adapter. It must not be described as the complete multi-agent interaction API.

### 5.2 Proposed run lifecycle endpoints

The following resource-oriented endpoints are a proposed design for the interactive multi-agent mode:

| Method | Proposed path | Purpose |
|---|---|---|
| POST | `/v1/runs` | Create a run from a user request and selected interaction mode |
| GET | `/v1/runs/{run_id}` | Read current run state and metadata |
| GET | `/v1/runs/{run_id}/events` | Subscribe to ordered run events |
| POST | `/v1/runs/{run_id}/messages` | Add a user message/steering instruction to an active run |
| POST | `/v1/runs/{run_id}/cancel` | Request cancellation of an active run |
| POST | `/v1/runs/{run_id}/approval` | Submit an explicit approval/rejection decision |
| POST | `/v1/runs/{run_id}/arbitration` | Submit a user's resolution of a surfaced agent conflict |

These paths are proposed, not deployed. Their final naming, authentication scheme, transport, and request schemas must be reviewed before implementation.

### 5.3 Run creation request

A proposed run-creation request should contain:

- `client_request_id`: caller-generated idempotency key;
- `mode`: `conversation` or `planning`;
- `messages`: ordered conversation input, including the current user message;
- `interaction_policy_id`: approved policy/configuration identifier, where applicable;
- `metadata`: bounded client metadata that is explicitly non-authoritative.

The client must not be allowed to submit or override:

- PEIS policy snapshots;
- capability inventories;
- authority classifications;
- validation outcomes;
- determinism envelopes;
- stop-state decisions;
- execution permissions.

Those values are resolved and bound by PEIS.

### 5.4 Run state

The run state machine should explicitly represent at least:

- `ACCEPTED`
- `RUNNING`
- `AWAITING_USER_INPUT`
- `AWAITING_APPROVAL`
- `AWAITING_ARBITRATION`
- `COMPLETED`
- `FAILED`
- `CANCEL_REQUESTED`
- `CANCELLED`
- `CONFLICT`
- `HALTED`

These are proposed lifecycle labels, not replacements for the canonical PEIS StopState enum. The run lifecycle and PEIS stop-state algebra are separate concepts and must be mapped explicitly.

A terminal run cannot silently transition back to RUNNING. A new evaluation/run is required where the governing contracts require a new context.

## 6. Ordered event/message contract

The multi-agent client needs an ordered event stream. Server-Sent Events (SSE) is a candidate transport for one-way server-to-client updates, with separate HTTP commands for user input and control. WebSocket is an alternative if bidirectional low-latency interaction is proven necessary. The transport decision is not finalized in the historical corpus.

Regardless of transport, the logical event contract should support:

| Event type | Required meaning |
|---|---|
| `run.accepted` | Run created and assigned an ID |
| `run.started` | Orchestration began |
| `agent.turn.started` | A named agent began a turn |
| `agent.message.delta` | Optional partial message content, if streaming is enabled |
| `agent.message.completed` | Complete distinct agent message |
| `user.input.required` | Runtime is waiting for user direction |
| `approval.required` | A specific candidate requires approval |
| `approval.recorded` | User approval/rejection was recorded |
| `conflict.detected` | Conflict surfaced and execution blocked |
| `arbitration.required` | User resolution is required |
| `run.cancel_requested` | Cancellation request accepted |
| `run.cancelled` | Run stopped and reached cancelled terminal state |
| `run.completed` | Run completed normally |
| `run.failed` | Run failed with a safe, structured error |
| `run.halted` | PEIS entered a HALT state |

Every event should include:

- `event_id`;
- `run_id`;
- monotonically increasing `sequence` within the run;
- `event_type`;
- `created_at_utc`;
- `payload`.

Agent message events additionally include:

- `message_id`;
- `agent_id` (for example `local_ai` or `chatgpt`);
- `turn_number` for that agent;
- `content` or a content delta;
- `in_reply_to_message_id`, when applicable;
- `authority_class` or an equivalent explicit non-authoritative classification.

Agent messages are distinct conversational records. They are not PEIS decisions or executable artifacts.

The event log must support reconnect/replay from a last-seen sequence or event cursor. Replayed events must retain their original IDs and ordering and must not cause a provider turn or side effect to execute again.

## 7. Provider adapter contract

### 7.1 Existing Local AI / Ollama adapter

Current source: `src/peis/runtime/providers/ollama.py`.

The existing adapter defines:

- `OllamaGenerationRequest`: prompt, optional system prompt, temperature, stream flag;
- `OllamaGenerationResult`: model, normalized response text, raw response;
- `OllamaProvider.generate(...)`: configured Ollama generation call.

Current behavior:

- uses the configured Ollama generate endpoint;
- passes the configured local model name;
- applies the configured local provider timeout;
- normalizes the response text;
- raises explicit provider errors for request, HTTP, JSON, and response-shape failures.

The adapter is currently synchronous and its request model has a stream flag, but the current implementation does not demonstrate an event-streaming interface to the gateway.

### 7.2 Existing ChatGPT/OpenAI adapter

Current source: `src/peis/runtime/providers/openai.py`.

The existing adapter defines:

- `OpenAIChatRequest`: system prompt, user prompt, temperature;
- `OpenAIChatResult`: model, normalized response text, raw response;
- `OpenAIProvider.generate(...)`: configured OpenAI Responses API call.

Current behavior:

- uses the configured OpenAI model and API key;
- applies the configured OpenAI timeout;
- submits system and user input;
- normalizes the response's output text;
- raises explicit provider errors for provider and response failures.

The current adapter is synchronous and does not expose a streaming event interface to the gateway.

### 7.3 Required normalized provider interface

The gateway/runtime should depend on provider-neutral contracts rather than provider SDK objects.

A normalized provider call should carry:

- run ID and turn ID;
- agent identity and role;
- system/developer instructions assigned by PEIS;
- ordered conversation context permitted for that agent;
- operation mode;
- model identity/configuration reference;
- timeout/deadline;
- cancellation signal;
- output/streaming preference.

A normalized result should expose:

- provider and model identity;
- complete response text or ordered content events;
- provider request/response identifiers where available;
- usage metadata where available;
- finish/termination reason;
- structured provider error classification;
- raw provider payload only within the protected diagnostic boundary.

Provider adapters must not:

- decide turn order;
- exceed the run's turn budget;
- create PEIS authority;
- validate or authorize plans;
- perform execution;
- silently switch providers/models when the configured provider fails.

### 7.4 Dependency injection and testability

Runtime orchestration should receive provider interfaces as dependencies. Unit tests must use deterministic fake providers and must not require live model credentials or network access.

Provider failures must become explicit run outcomes. A failed provider call must not silently count as a valid agent response or be replaced by an invented response.

## 8. Turn sequencing and conversation context

### 8.1 Interactive conversation sequence

The default bounded interactive sequence is:

```text
User
  |
  v
Local AI — turn 1
  |
  v
ChatGPT — turn 1
  |
  v
Local AI — turn 2 (optional)
  |
  v
ChatGPT — turn 2 (optional)
  |
  v
Stop at completion, user control, conflict, approval gate,
failure, timeout, or the hard turn budget.
```

Each agent receives the original user request plus the relevant ordered conversation history, including the preceding agent's message.

The second turn for an agent is optional. The system may stop earlier when the task is complete, when user input is required, or when a governance condition prevents continuation.

### 8.2 Planning sequence is not the same loop

The planning control plane's local-draft/validator/conditional-adjudicator sequence remains authoritative for planning. It is not replaced by the interactive conversation loop.

If a user asks an ordinary question, the gateway must not force it into a PEIS action plan. If the user asks for a governed plan, the request must enter planning mode and use the Planning Control Plane.

### 8.3 Turn accounting

A turn is one completed provider response for one agent. Partial streaming chunks do not count as separate turns.

The maximum per interactive cycle is:

- Local AI: 2 completed turns.
- ChatGPT: 2 completed turns.

No retry, reconnect, or client refresh may reset the turn budget for the same run.

A retry after a provider failure must be governed by an explicit retry policy and count against the run's allowed attempt/turn budget. Unbounded retries are prohibited.

## 9. User interruption, steering, and cancellation

### 9.1 Between-request control

A new user request can start a new cycle and redirect the next operation. Commands such as stop, revise, ignore the previous direction, or do this instead must be interpreted as user control, not as agent instructions that override the user.

### 9.2 Mid-flight interruption

The historical design explicitly states that interruption during an active provider call is not automatic. It must be deliberately implemented.

Minimum requirements:

1. Assign a unique run ID before provider execution begins.
2. Track the active run and current provider call.
3. Expose a user-accessible cancel/interrupt action.
4. Record the cancellation request.
5. Stop scheduling any subsequent agent turns immediately.
6. Propagate cancellation to the provider call where the provider/client supports it.
7. If an in-flight call cannot be interrupted, wait only for its bounded timeout/completion boundary, discard its output for further orchestration, and do not start another turn.
8. Persist the final cancellation outcome and retain already completed messages as immutable run history.
9. Require a new run/evaluation for further work.

A cancellation request must not be mistaken for a successful cancellation until the runtime confirms the terminal state.

### 9.3 Steering while a run is active

The user may submit a steering message while the run is active.

The runtime must define a safe turn boundary:

- do not mutate the input of a provider call already in progress;
- accept the steering message as a new ordered user message;
- stop or pause future agent turns until the message is incorporated;
- make clear to the user whether the active provider call can be interrupted or whether the steering instruction takes effect at the next safe boundary;
- preserve the previous messages and record the steering message as a distinct event.

Steering must not silently rewrite historical agent messages or prior PEIS artifacts.

## 10. Approval gates

Approval is a first-class runtime state, not merely a boolean configuration option.

When approval is required:

1. The runtime creates the exact candidate requiring approval.
2. It binds the candidate to the run, relevant context, and candidate identity/hash.
3. It emits `approval.required` and transitions to `AWAITING_APPROVAL`.
4. No gated action or continuation occurs while approval is pending.
5. The user explicitly approves or rejects that exact candidate.
6. The decision is recorded with actor, timestamp, candidate identity, and decision.
7. If approved, processing continues only within the approved scope.
8. If rejected, the run follows the configured rejection path; it must not silently proceed.
9. If the candidate or bound context changes, prior approval is invalid and a new approval is required.

Approval does not override PEIS validation, capability legality, policy, or execution authorization. User approval cannot make an invalid plan valid.

## 11. Conflict and HALT integration

The gateway/runtime must integrate the contracts in `MULTI_AGENT_OPERATING_AND_CONFLICT_RESOLUTION_CONTRACT.md`.

- Unresolved incompatible agent outputs create a conflict record and enter the canonical `CONFLICT` stop state.
- Execution remains blocked until user arbitration.
- The user's arbitration becomes new input and starts a new evaluation context.
- `HALT_CONFLICT` and `HALT_STRUCTURAL` enter HALT MODE.
- HALT MODE disables planning and execution in the halted context and permits only the explicitly allowed read-only operations and HALT record persistence.
- No gateway fallback, provider retry, or alternate endpoint may bypass these controls.

The gateway run lifecycle status is not a substitute for the canonical PEIS StopState.

## 12. Error and timeout contract

The API must return or emit explicit, safe error classifications for:

- malformed request;
- unsupported interaction mode;
- unauthorized/unknown run;
- provider unavailable;
- provider timeout;
- provider response invalid;
- turn budget exhausted;
- planning validation failure;
- conflict requiring arbitration;
- approval rejected or expired;
- cancellation accepted/completed;
- HALT state;
- internal runtime failure.

Errors must include a stable error code, safe human-readable message, run ID where one exists, and retryability classification. They must not expose API keys, credentials, hidden prompts, or sensitive provider configuration.

Provider timeout, request timeout, and cancellation deadline are distinct controls. A timeout must not silently trigger another provider or reset the turn budget.

## 13. Security, identity, and persistence

- Authenticate clients before allowing run creation, user messages, cancellation, approval, or arbitration.
- Authorize every run operation against the run owner/session.
- Use idempotency keys for run creation and user control commands.
- Enforce request-size, message-count, and content limits.
- Treat client-supplied agent labels, authority classes, policy IDs, and capability lists as untrusted.
- Never expose provider credentials or raw secret configuration.
- Keep provider raw payloads within the protected diagnostic boundary.
- Persist the ordered event/message history needed to inspect, reconnect, and audit a run.
- Persist authoritative PEIS artifacts through the artifact store, not through an ad hoc gateway transcript store.
- Keep conversational run history distinct from authoritative planning/decision artifacts.
- Record the context and provider/model identity needed for traceability.
- Ensure reconnect/replay does not duplicate provider calls or side effects.

## 14. Current repository implementation assessment

This is a source-level assessment of the current default branch. It does not claim that tests or live Open WebUI integration were executed during this document recovery.

### 14.1 Present

| Requirement area | Current implementation |
|---|---|
| FastAPI gateway | `src/peis/runtime/gateway/api.py` |
| Health endpoint | `GET /health` |
| OpenAI-compatible model listing | `GET /v1/models` |
| OpenAI-compatible completion endpoint | `POST /v1/chat/completions` |
| Request/response dataclasses | `src/peis/runtime/gateway/schemas.py` |
| Local provider adapter | `src/peis/runtime/providers/ollama.py` |
| OpenAI provider adapter | `src/peis/runtime/providers/openai.py` |
| Gateway turn configuration | `src/peis/runtime/gateway/config.py` |
| Gateway provider loop | `src/peis/runtime/gateway/orchestrator.py` |
| Planning conversation engine | `src/peis/planning/conversation_engine.py` |

### 14.2 Material gaps

1. The current gateway is synchronous and returns one assistant message.
2. It extracts only the last user message from the OpenAI-compatible request; it does not preserve the complete multi-turn conversation as a visible run.
3. The gateway has no run resource, active-run registry, event stream, or reconnect/replay cursor.
4. No separate agent message/event is returned to the UI.
5. No user steering endpoint exists for an active run.
6. No cancellation endpoint or active provider cancellation manager exists.
7. The current `ConversationEngine` executes its fixed four calls synchronously and only checks `user_control.stop` before the first provider call. It does not check for interruption between turns or propagate cancellation to active calls.
8. The current `ConversationEngine` returns a conversation log after the full sequence, not a progressive user-visible event stream.
9. No first-class approval-pending state or approval decision endpoint is present in the inspected gateway.
10. The current gateway `require_approval` configuration field is not proof that approval is enforced.
11. The provider adapters expose synchronous calls; the Ollama request includes a stream flag, but no gateway-level normalized stream/event interface is present. The OpenAI adapter uses a non-streaming Responses API call.
12. No authenticated run ownership/authorization model is demonstrated by the inspected API.
13. No conflict arbitration endpoint or conflict-event integration is demonstrated by the inspected gateway.
14. The gateway orchestrator can accept a parseable local result before ChatGPT has responded; that behavior is not equivalent to the locked default conversation turn cycle or the separate governed planning path.
15. The current gateway path does not demonstrate that planning requests pass through the complete snapshot-bound Planning Control Plane.
16. The existing OpenAI-compatible completion endpoint is a compatibility interface only. It does not fulfill the later clarified multi-speaker user experience.

### 14.3 Implementation status

The repository contains useful foundations: a FastAPI entry point, provider adapters, configuration, a synchronous orchestration loop, and a separate planning conversation engine.

It does not yet implement the complete run/event/user-control API described in this document. In particular, visible distinct agent messages, live steering, active cancellation, and approval gates remain outstanding.

## 15. Required implementation sequence

Implementation should proceed in controlled stages and reuse existing modules rather than creating competing orchestration systems.

1. **Resolve module ownership.** Reconcile `GatewayOrchestrator`, `ConversationEngine`, `PlanningRuntime`, and the other existing orchestration modules. Establish one canonical entry point per operation mode.
2. **Finalize the frontend integration mechanism.** Inspect the actual deployed Open WebUI version/configuration and determine whether a supported extension can render distinct agent messages and control events. If not, define a separate PEIS interaction client. Do not rely on undocumented chat APIs.
3. **Lock the run/event schema.** Finalize run states, event types, message identity, sequence ordering, replay, and idempotency.
4. **Implement run lifecycle storage.** Track active runs and their ownership, state, deadline, turn counters, and event cursor.
5. **Normalize provider interfaces.** Add provider-neutral interfaces and dependency injection; preserve provider-specific implementations behind adapters.
6. **Implement interactive conversation orchestration.** Enforce Local AI → ChatGPT → optional Local AI → optional ChatGPT, with the two-turn-per-agent cap and user-intervention boundaries.
7. **Implement event delivery.** Deliver distinct agent messages progressively to the UI using the transport selected in Step 2.
8. **Implement steering and cancellation.** Support active-run control, safe turn boundaries, cancellation propagation, and deterministic cancelled terminal states.
9. **Implement approval gates.** Bind approval to the exact candidate/context and block gated continuation until a user decision is recorded.
10. **Integrate conflict and HALT governance.** Use the canonical conflict/HALT artifacts and stop-state algebra; do not duplicate them in the gateway.
11. **Route planning mode through PlanningRuntime.** Ensure planning uses session snapshots, capability/policy binding, PEIS validation, escalation, and artifact persistence.
12. **Preserve compatibility mode.** Keep the existing OpenAI-compatible endpoint only as a clearly scoped single-response adapter if still required.
13. **Add deterministic tests.** Use fake providers to test ordering, turn limits, event ordering/replay, steering, cancellation, approval, conflict arbitration, HALT, errors, and provider timeouts.
14. **Run actual integration verification.** Verify the deployed Open WebUI integration and the end-to-end PEIS route; document what is proven and what remains unsupported.

## 16. Acceptance criteria

The gateway and interaction system satisfy this contract only when:

- ordinary conversation is not forcibly converted into an action plan;
- planning requests use the governed Planning Control Plane;
- the two agents appear as distinct speakers in the intended interaction mode;
- both agents receive the relevant conversation context and can respond to each other;
- agent messages are visible as they occur, not only after the entire run;
- no more than two turns per agent occur in one interactive cycle;
- the user can steer and interrupt an active run;
- cancellation prevents subsequent agent turns and reaches a confirmed terminal state;
- user approval is a real, recorded gate bound to the exact candidate;
- agent messages remain non-authoritative;
- unresolved conflict blocks progression and requires user arbitration;
- HALT MODE blocks planning/execution in the halted context;
- provider failures/timeouts are explicit and do not silently switch authority paths;
- event replay does not duplicate model calls or side effects;
- run history and authoritative PEIS artifacts remain distinct;
- the Open WebUI integration uses a verified supported mechanism or a separate client;
- tests prove the behavior with deterministic fake providers and integration tests prove the deployed frontend behavior.

---

## 17. Decisions still requiring explicit confirmation

The historical corpus establishes the required user experience and governance boundaries, but does not finalize all transport/API implementation choices.

The following must remain open until verified and explicitly selected:

1. **Frontend mechanism:** supported Open WebUI extension/custom integration versus a dedicated PEIS multi-agent interaction client.
2. **Event transport:** SSE plus HTTP control endpoints versus WebSocket.
3. **Message persistence policy:** retention period and storage location for conversational run events, distinct from PEIS artifacts.
4. **Authentication model:** how the gateway authenticates clients and authorizes run ownership.
5. **Approval policy mapping:** which operation classes require approval and whether approval is required before a plan is emitted, before execution, or both.
6. **Steering semantics:** whether steering pauses the run, cancels the current provider call when possible, or takes effect at the next safe turn boundary.
7. **Compatibility endpoint scope:** whether `/v1/chat/completions` remains enabled for single-response clients after the multi-agent interaction surface is delivered.

These are implementation decisions, not permission to weaken the recovered requirements.

---

**End of Gateway API and Multi-Agent Interaction Contract.**
