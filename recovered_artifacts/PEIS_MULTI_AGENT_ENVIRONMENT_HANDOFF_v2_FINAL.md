# PEIS — MULTI-AGENT ENVIRONMENT (FINAL HAND-OFF)

## OBJECTIVE (NON-NEGOTIABLE)

Create an environment where:

> **User + ChatGPT (reasoning) + Local AI (memory/retrieval) interact in a single conversation flow**

With enforced behavior:
1. Local AI responds first
2. ChatGPT refines / corrects
3. Output is structured and usable
4. User remains authority

## CURRENT REAL STATE (VERIFIED)

### Infrastructure
- Open WebUI is running and accessible.
- Ollama running on XPS at:
  ```
  http://192.168.1.253:11434
  ```
- Local model:
  ```
  qwen2.5:3b
  ```

### What works
- Local AI callable via HTTP.
- ChatGPT callable via API.
- Sequential loop works in terminal:
  ```
  input → local → ChatGPT → output
  ```

### What does NOT work
- Injecting messages into Open WebUI via API.
- Attaching to existing chat threads.
- Using `/api/chat/completions` for UI message control.
- Using `/api/chats/{id}/messages` (405).

## CRITICAL DISCOVERY (LOCK THIS)

Open WebUI is NOT designed to accept external message injection into active chats in a stable way.

Therefore, do NOT:
- attempt message injection into existing rooms;
- attempt to replay agent messages into UI;
- attempt to control chat state via undocumented endpoints.

## CORRECT ARCHITECTURE (MANDATORY)

Replace:

`Open WebUI → model`

With:

`Open WebUI → ORCHESTRATOR → (local AI → ChatGPT) → result → Open WebUI`

## SYSTEM ROLES

### User
- Authority.
- Can stop execution at any time.

### Local AI (qwen)
- First-pass generator.
- Provides draft / raw output.

### ChatGPT
- Enforces structure.
- Corrects / validates output.
- Final authority on format.

### Orchestrator (core component)
- Controls execution order.
- Enforces constraints.
- Combines outputs.
- Returns final result.

## REQUIRED BEHAVIOR

For input `run test suite`, system must produce:

```json
{
  "objective": "run test suite",
  "steps": [
    { "action_type": "run_pytest" }
  ]
}
```

No explanations, questions, or conversational fluff.

## WHAT MUST BE BUILT (ONLY THIS)

### 1. Orchestrator endpoint

A service that:
- accepts:
  ```json
  { "message": "..." }
  ```
- executes:
  ```text
  local AI → ChatGPT
  ```
- returns final structured output.

### 2. Open WebUI integration

Instead of calling OpenAI directly, Open WebUI must call:

`http://<orchestrator>/v1/chat/completions`

### 3. Output contract

ChatGPT must return:
- valid JSON
- no extra text
- deterministic structure

## HARD RULES (DO NOT VIOLATE)

- Do NOT attempt UI injection again.
- Do NOT debug Open WebUI endpoints.
- Do NOT create multi-agent loops inside UI.

All coordination happens outside, then returns a single result.

## SUCCESS CONDITION

User types `run test suite` in Open WebUI:
1. request goes to orchestrator;
2. local AI runs;
3. ChatGPT refines;
4. final JSON is returned;
5. it appears in UI as a normal assistant response.

## FAILURE CONDITION

- Multiple messages injected into UI.
- Agents appear as separate speakers in UI.
- Any reliance on undocumented API routes.

## NEXT STEP (FOR NEW CHAT)

“Build the orchestrator endpoint and wire Open WebUI to use it instead of OpenAI”.

## FINAL NOTE

This is the correct architecture boundary.

Previous failure was caused by trying to control UI state instead of controlling execution flow.
