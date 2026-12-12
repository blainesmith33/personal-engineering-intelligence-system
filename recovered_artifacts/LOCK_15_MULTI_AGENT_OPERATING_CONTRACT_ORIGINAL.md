# LOCK 15 — MULTI-AGENT OPERATING CONTRACT (FINAL)

**STATUS:** LOCKED  
**SCOPE:** PEIS Environment Runtime (User + Local AI + ChatGPT + PEIS Control Plane)

---

# CORE PRINCIPLE

The system operates as a **governed multi-agent loop**, where:

- **User** = authority
- **Local AI** = memory / retrieval layer
- **ChatGPT** = reasoning / adjudication layer
- **PEIS** = validation / execution / artifact authority

No component may exceed its assigned authority boundary.

---

# ROLE DEFINITIONS (BINDING)

## 1. User (Authority Layer)

- Final decision authority
- May:
  - halt system
  - override any agent output
  - approve/reject actions
- Cannot be overridden by any subsystem

## 2. Local AI (Memory / Retrieval Layer)

- Responsibilities:
  - retrieve prior artifacts
  - provide context
  - surface relevant history
  - suggest grounded inputs

- Prohibited:
  - making decisions
  - generating authoritative plans
  - bypassing validation
  - defining identity or policy

## 3. ChatGPT (Reasoning / Adjudication Layer)

- Responsibilities:
  - refine plans
  - critique outputs
  - resolve ambiguity
  - perform second-pass repair

- Prohibited:
  - executing actions
  - bypassing validator
  - inventing capabilities
  - overriding PEIS validation

## 4. PEIS Control Plane (Authority Enforcement Layer)

- Responsibilities:
  - validation (hard gate)
  - capability legality enforcement
  - artifact generation
  - determinism enforcement
  - stop-state enforcement

- Absolute authority over:
  - what is valid
  - what can execute
  - what becomes an artifact

---

# TURN ORDER (DETERMINISTIC)

Default cycle:

1. **Local AI → Suggest / Retrieve**
2. **ChatGPT → Refine / Structure**
3. **Local AI → Expand / Provide Additional Context (optional)**
4. **ChatGPT → Final Critique / Stabilization**
5. **PEIS → Validate / Accept / Reject**

## RULES

- Local AI always initiates (unless no retrieval needed)
- ChatGPT always produces final structured output before PEIS
- PEIS always has final gate before execution

---

# STOP RULE (HARD)

If the user issues:

→ "stop" (or equivalent)

System must:

- immediately halt all agent interaction
- freeze current state
- await explicit user instruction

No agent may continue autonomously.

---

# DISAGREEMENT RESOLUTION (LOCKED)

If:

- Local AI proposes X
- ChatGPT rejects or alters X
- Conflict remains unresolved

→ **MANDATORY USER ARBITRATION**

## PROHIBITED RESOLUTION STRATEGIES

- ChatGPT dominance
- Local AI dominance
- silent compromise
- probabilistic selection

---

# TURN BUDGET (ANTI-RUNAWAY CONTROL)

Default limits:

- Local AI: max 2 turns per cycle
- ChatGPT: max 2 turns per cycle

If exceeded:

→ **FORCED ESCALATION TO USER**

---

# ESCALATION CONDITIONS (MANDATORY)

System must escalate when:

- validation fails after repair
- ambiguity cannot be resolved deterministically
- disagreement persists
- required data is unavailable (per LOCK 11)
- stop-state enters:
  - CONFLICT
  - HALT_CONFLICT
  - HALT_STRUCTURAL

---

# ARTIFACT BOUNDARY (CRITICAL)

## Persisted (PEIS artifacts)

- validated plans
- failure cases
- correction cases
- escalation payloads
- decision artifacts

## Non-Persisted (Ephemeral)

- conversational exchanges
- intermediate suggestions
- raw reasoning traces

## RULE

No artifact may be created without:

- validation pass
- snapshot binding
- determinism envelope

---

# LOOP INTEGRATION (SYSTEM MODEL)

The system operates as:

```
Local AI (RAG)
    ↓
ChatGPT (Reasoning)
    ↓
PEIS (Validate / Execute / Store)
    ↓
Artifact Store
    ↓
Local AI (retrieval updates)
```

## INVARIANT

Artifacts are the **only memory** that persists across runs.

No hidden state.

No implicit learning.

---

# AUTHORITY HIERARCHY (FINAL)

| Layer | Authority Level |
|---|---|
| User | Absolute |
| PEIS | Enforcement |
| ChatGPT | Reasoning only |
| Local AI | Retrieval only |

---

# HARD PROHIBITIONS

The system must never:

- allow Local AI to make decisions
- allow ChatGPT to bypass validation
- allow execution without PEIS approval
- allow disagreement to resolve without user
- allow infinite agent loops
- allow artifacts from unvalidated data

---

# DOCTRINE

This is not a chat system.

This is a **governed, multi-agent execution environment**.

- Agents propose
- PEIS enforces
- User decides

---

**LOCK 15 — FINALIZED AND BINDING**
