# PEIS — PLANNING + MULTI-AGENT ENVIRONMENT

**STATUS: FUNCTIONAL (UNSTABLE CONVERSATION LAYER)**

## WHAT IS WORKING (DO NOT RE-DIAGNOSE)

### 1. Infrastructure
- FastAPI server running on XPS (:8000)
- Accessible from Steam Deck via network
- SSH workflow established (ssh xps, run_peis.sh)

### 2. Execution Path
Steam Deck → HTTP → XPS → PEIS → Response

### 3. Planning Pipeline (LOCKED)
draft → validate → (optional repair) → final plan

Validator enforces:
- schema
- allowed actions

Output is deterministic and correct.

### 4. Capability Enforcement
- run_pytest correctly allowed
- illegal actions rejected

### 5. Local Model Integration (PARTIAL)
- qwen2.5:3b successfully invoked via Ollama
- responding correctly
- reachable at 127.0.0.1:11434

## CURRENT SYSTEM BEHAVIOR

### Conversation Loop
local_ai → chatgpt → local_ai → chatgpt → runtime

### Observed Output

Local AI produces:
- verbose natural language
- pseudo-structured JSON (incorrect schema)

ChatGPT = echo (NOT REAL)

Result: validator ignores garbage; runtime still produces valid plan:

```json
{
  "objective": "run test suite",
  "steps": [{"action_type": "run_pytest"}]
}
```

## CURRENT PROBLEMS

### 1. Conversation Layer is Weak
- local AI is unguided
- produces irrelevant format
- no grounding
- no constraint shaping

### 2. ChatGPT is NOT wired
Currently echo function; not performing:
- repair
- critique
- structure enforcement

### 3. Latency / Stability
qwen calls are:
- slow
- occasionally timeout-prone
- loop amplifies latency

### 4. Multi-agent loop is not yet useful
It runs but does not improve output quality.

## WHAT THIS SYSTEM ACTUALLY IS RIGHT NOW

A governed planning runtime with a pluggable multi-agent interface.

NOT yet:

A collaborative reasoning system.

## NEXT TARGET (DO NOT DEVIATE)

### STEP 1 — Replace ChatGPT Stub (CRITICAL)

Replace:

`chatgpt_fn = echo`

With a real ChatGPT call (YOU as reasoning layer).

Purpose:
- enforce structure
- repair outputs
- constrain local AI

### STEP 2 — Constrain Local AI

Current: "Respond with suggestion"

Needs: "You MUST output JSON matching schema"

### STEP 3 — Reduce Loop Complexity

Current: 4 turns

Target:

`local → chatgpt → runtime`

### STEP 4 — Add Retrieval (later, not now)

- prior plans
- failures
- validated outputs

## IMPORTANT INSIGHT

The system is NOT broken.

It is behaving exactly as designed:

- models generate garbage
- validator enforces correctness
- system remains stable

That is:

correct architecture, incomplete intelligence.

## DO NOT DO NEXT

Do NOT:
- re-debug networking
- re-debug Ollama
- re-touch validator
- re-touch pipeline

Those are DONE.

## WHAT YOU SHOULD DO NEXT

Start a new chat with:

**PEIS — CONVERSATION LAYER HARDENING**  
**STATUS: HANDOFF FROM FUNCTIONAL RUNTIME**

Paste this handoff.

Then:
- wire real ChatGPT adjudication
- reshape prompts
- collapse the loop
- make the system actually “think”
