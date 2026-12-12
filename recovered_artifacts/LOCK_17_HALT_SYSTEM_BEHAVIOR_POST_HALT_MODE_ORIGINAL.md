# LOCK 17 — HALT SYSTEM BEHAVIOR (POST-HALT MODE) (FINAL)

**STATUS:** LOCKED  
**SCOPE:** All PEIS Runtime Behavior After HALT_CONFLICT / HALT_STRUCTURAL

---

# CORE PRINCIPLE

A HALT state represents a **non-recoverable condition within the current evaluation context**.

The system must:

- **preserve state**
- **prevent unsafe progression**
- **remain inspectable**
- **require explicit user action to continue**

---

# HALT STATES (FROM STOP-STATE ALGEBRA)

- `HALT_CONFLICT`
- `HALT_STRUCTURAL`

These are **terminal and non-resumable within the same evaluation context**.

---

# POST-HALT SYSTEM MODE (MANDATORY)

Upon entering a HALT state:

→ System transitions into **HALT MODE**

## HALT MODE PROPERTIES

### 1. Execution Disabled
- No plans may execute
- No actions may be dispatched
- No side effects allowed

### 2. Planning Disabled
- No new plans may be generated within the halted context
- Planning pipeline is frozen

### 3. Automatic Recovery Forbidden
- No retries
- No auto-repair loops
- No fallback strategies

### 4. Read-Only Operations Allowed

System may:
- inspect artifacts
- query stored data
- retrieve history
- explain failure state

### 5. No State Mutation
- No artifact modification
- No identity updates
- No registry writes

Exception:
- HALT artifacts themselves may be recorded

---

# HALT ARTIFACT (MANDATORY)

A halt MUST produce a persisted artifact:

```json
{
  "halt_record_id": "halt_<deterministic_id>",
  "halt_type": "HALT_CONFLICT | HALT_STRUCTURAL",
  "triggering_artifact_id": "string",
  "reason": "string",
  "evidence_binding": { "...": "..." },
  "policy_snapshot_id": "pol_<id>",
  "determinism_envelope": { "...": "..." },
  "requires_human_action": true,
  "halted_at_utc": "timestamp"
}
```

---

# HUMAN RECOVERY (MANDATORY)

Exit from HALT MODE requires explicit user intervention.

## Allowed Recovery Actions

User may:
- modify input parameters
- resolve conflicts manually
- approve override (if policy allows)
- restart evaluation with new context

## Forbidden Recovery

System must NOT:
- resume automatically
- reuse halted evaluation context
- silently re-run with modified assumptions

---

# RECOVERY RULE (DETERMINISTIC)

Recovery always creates a **new evaluation context**, meaning:
- new determinism envelope
- new artifact IDs
- no mutation of halted artifacts

---

# HALT TYPE SEMANTICS

## HALT_CONFLICT
- conflicting authoritative data
- unresolved identity/policy contradiction

System behavior:
- requires human resolution of conflict

## HALT_STRUCTURAL
- schema violation
- missing required invariants
- invalid system state

System behavior:
- requires correction of structure/configuration

---

# INTERACTION WITH OTHER LOCKS

- LOCK 7 → stop-state algebra enforcement
- LOCK 11 → retrieval failure may trigger halt
- LOCK 15 → agents must stop immediately
- LOCK 16 → halt artifacts must be deterministic

---

# HARD PROHIBITIONS

System must never:
- continue execution after HALT
- downgrade HALT to softer state
- auto-resolve conflicts
- mutate halted artifacts
- hide HALT condition from user

---

# DOCTRINE

HALT is not an error.

HALT is a **safety boundary**.

It ensures:
- no invalid state propagates
- no silent corruption occurs
- all recovery is intentional

---

**LOCK 17 — FINALIZED AND BINDING**
