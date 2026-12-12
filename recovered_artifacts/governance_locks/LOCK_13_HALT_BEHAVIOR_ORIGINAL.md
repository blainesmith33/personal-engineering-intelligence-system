<!-- Historical source: extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md, lines 2034-2219. Preserved as originally recorded. -->

# 🔒 LOCK 13 — HALT BEHAVIOR (FINAL)

**STATUS:** LOCKED  
**SCOPE:** Termination Layer, Failure Handling, System Execution State

---

## 🧭 CORE RULE

A HALT state is a **hard system boundary** indicating that:

- correctness cannot be guaranteed  
- authority constraints cannot be satisfied  
- or structural integrity is compromised  

### Therefore:

> **The system must stop all authoritative and decision-bearing execution immediately.**

---

## 🧱 HALT TYPES (BINDING)

### 1. HALT_CONFLICT
Triggered when:
- conflicting authoritative identities (GA0) exist  
- conflicting policies (GA1) cannot be resolved  
- mutually exclusive authoritative decisions (GA2) are present  

---

### 2. HALT_STRUCTURAL
Triggered when:
- schema incompatibility or violation occurs  
- required artifacts are missing or invalid  
- determinism envelope cannot be satisfied  
- evidence binding is invalid or incomplete  
- system invariants are broken  

---

## ⚙️ SYSTEM STATE AFTER HALT

### A. AUTHORITATIVE EXECUTION

→ **FULL STOP (MANDATORY)**

The system must NOT:

- create or modify GA0 / GA1 / GA2 artifacts  
- perform promotion  
- execute EEO decisions  
- generate hardware procedures  
- update registry state  
- resolve conflicts automatically  

---

### B. NON-AUTHORITATIVE SUBSYSTEMS

→ **RESTRICTED CONTINUATION ALLOWED**

The following may continue:

- Retrieval (read-only)  
- Writer (GA6 / GA7 outputs only)  
- Exploratory analysis  
- Diagnostic inspection (read-only)  

### Constraints

Outputs must be explicitly marked:

- non-authoritative  
- non-binding  
- not eligible for promotion  

---

## 📦 HALT ARTIFACT (MANDATORY)

A HALT must emit a persisted artifact.

```json id="y7d1xk"
{
  "halt_id": "halt_<deterministic_id>",
  "halt_type": "HALT_CONFLICT | HALT_STRUCTURAL",
  "trigger_reason": "string",
  "affected_objects": [],
  "conflict_refs": [],
  "evidence_binding": {
    "primary_snapshot_id": "ev_<id>",
    "supplemental_snapshot_ids": []
  },
  "policy_snapshot_id": "pol_<id>",
  "system_state": "HALTED",
  "allowed_operations": [
    "READ_ONLY_RETRIEVAL",
    "WRITER_NON_AUTH",
    "DIAGNOSTIC_INSPECTION"
  ],
  "requires_human_resolution": true,
  "occurred_at_utc": "timestamp"
}
```

---

## 🔁 RESUMPTION RULE

A HALT state may only be cleared when:

- the root cause is resolved  
- conflicting entities/policies are reconciled  
- structural issues are corrected  
- a new valid evaluation context is established  

### Required:

- new evidence_snapshot_id  
- new evaluation cycle  
- new artifacts generated  

---

## 🚫 HARD PROHIBITIONS

During HALT, the system must never:

- auto-resolve conflicts  
- downgrade authority to bypass halt  
- continue promotion or decision-making  
- mutate registry or policy state  
- ignore structural violations  
- treat HALT as recoverable without intervention  

---

## 🔗 RELATION TO STOP-STATE ALGEBRA

HALT states are terminal conditions:

- HALT_CONFLICT  
- HALT_STRUCTURAL  

They override:

- UNKNOWN  
- UNKNOWN_PENDING  
- BLOCKED_HUMAN  

And prevent transition to:

- RESOLVED  

Until cleared.

---

## 🧠 DOCTRINE

If correctness cannot be guaranteed, the system must stop.  

Partial correctness is not acceptable for authoritative operations.  

Exploration may continue, but reality must not change.

---

## 🔒 ENFORCEMENT RULE

Any subsystem attempting to:

- create authoritative artifacts  
- perform promotion  
- execute decisions  

while in HALT state:

→ **SYSTEM VIOLATION → HARD FAIL**

---

## ✅ STATUS

**LOCK 13 — FINALIZED AND BINDING**
