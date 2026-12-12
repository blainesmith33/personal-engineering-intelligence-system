# LOCK 18 — MULTI-AGENT CONFLICT RESOLUTION (FINAL)

**STATUS:** LOCKED  
**SCOPE:** All Multi-Agent Interactions (Local AI, ChatGPT, PEIS) Where Outputs Disagree

---

# CORE PRINCIPLE

A conflict occurs when multiple agents produce **incompatible outputs that cannot be deterministically reconciled**.

Conflicts must:
- be explicitly detected
- be formally represented
- be persisted as artifacts
- be resolved only by the user

No implicit resolution is allowed.

---

# CONFLICT DEFINITION (MANDATORY)

A conflict exists if ANY of the following occur:

### 1. Structural Conflict
- different plan structures
- incompatible schemas
- non-alignable outputs

### 2. Semantic Conflict
- same structure, different meaning
- contradictory actions or conclusions

### 3. Authority Conflict
- disagreement involving:
  - identity
  - policy
  - decision outcomes

### 4. Validation Conflict
- one output passes validation
- another fails OR produces different valid structure

### 5. Retrieval Conflict
- local AI provides evidence that contradicts reasoning layer conclusions

---

# CONFLICT ARTIFACT (MANDATORY)

Every conflict must produce:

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
  "evidence_binding": { "...": "..." },
  "policy_snapshot_id": "pol_<id>",
  "determinism_envelope": { "...": "..." },
  "stop_state": "CONFLICT",
  "requires_human_resolution": true,
  "created_at_utc": "timestamp"
}
```

---

# DETECTION RULE (MANDATORY)

Conflict detection must occur:
- before validation finalization
- before execution
- after both agents have produced outputs

System must explicitly compare:
- structure
- legality
- meaning (where applicable)
- evidence alignment

If mismatch cannot be resolved deterministically:

→ conflict

---

# RESOLUTION RULE (BINDING)

The only valid resolution is **USER ARBITRATION**.

The user may:
- select one output
- modify output
- request regeneration
- override both outputs

The system must:
- apply chosen resolution as new input
- create new evaluation context (LOCK 16)
- NOT mutate existing conflict artifact

---

# PROHIBITED RESOLUTION

The system must NOT:
- pick “best” output automatically
- merge outputs heuristically
- prefer ChatGPT
- prefer local AI
- retry silently until convergence

---

# STOP-STATE INTEGRATION

All conflicts produce:

`StopState.CONFLICT`

Escalation behavior:
- enters escalation path
- blocks execution
- triggers user intervention requirement

---

# RECOVERY FLOW

After user resolution:
1. new input created
2. new evaluation begins
3. new determinism envelope
4. new artifact chain

---

# CONFLICT SEVERITY (OPTIONAL EXTENSION)

Severity classification (optional future use):
- LOW → minor structural mismatch
- MEDIUM → semantic disagreement
- HIGH → authority conflict
- CRITICAL → validation contradiction

This severity classification is not required for core enforcement.

---

# DETERMINISM RULE

Given identical:
- agent outputs
- evidence binding
- policy snapshot
- system state

→ conflict artifact must be identical

---

# RELATION TO OTHER LOCKS

- LOCK 15 → defines agents + roles
- LOCK 16 → conflict artifact must be deterministic
- LOCK 17 → unresolved conflict may escalate to HALT_CONFLICT
- LOCK 11 → retrieval conflicts may originate from restricted surfaces

---

# HARD PROHIBITIONS

The system must never:
- suppress conflicts
- resolve conflicts automatically
- downgrade conflict to non-blocking state
- allow execution under conflict

---

# DOCTRINE

Disagreement is not noise.

Disagreement is **signal**.

Conflicts must be surfaced, not hidden.

---

**LOCK 18 — FINALIZED AND BINDING**
