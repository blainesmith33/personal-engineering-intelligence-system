Yes. There are still a **small number of high-leverage questions** that should be asked *now* while that context is still accessible. These are not repeats—they target **residual ambiguity that was not fully resolved in your assessment**.

I am filtering aggressively: only questions that materially affect correctness, determinism, or governance.

---

# 🔍 REMAINING QUESTIONS FOR PREVIOUS CHAT

## 1. 🔒 VALIDATED Artifact — Minimal Schema Definition
You already decided:

> VALIDATED = persisted transition artifact (not an authority class)

### ❗ Question:
What is the **minimum required schema** for a VALIDATED artifact?

Specifically:
- Does it require:
  - `source_object_id` (GA6/GA7 origin)?
  - `validation_checks[]` (explicit results)?
  - `evidence_snapshot_id`?
  - `validator_identity` (what performed validation)?
  - `timestamp` + version?

### Why this matters:
Without this, promotion becomes **non-reproducible**.

---

## 2. 🔒 Evidence Snapshot Composition (Determinism Envelope Binding)
You selected a **hybrid model**, but not fully specified.

### ❗ Question:
When a decision references evidence, is the binding:

- **Single canonical snapshot ID only**
- OR
- **Canonical snapshot + ordered list of subordinate snapshot IDs**

### Required clarification:
Is the binding:
```
decision → evidence_snapshot_id
```
or
```
decision → {
  primary_snapshot_id,
  supplemental_snapshot_ids[]
}
```

### Why:
This directly affects:
- reproducibility
- comparison logic
- artifact hashing

---

## 3. 🔒 Retrieval Surface Enforcement — Failure Behavior
You locked:

> Hard enforcement (not soft ranking)

### ❗ Question:
If a query requests something that **requires a disallowed surface**, what happens?

Options:
- A. Hard fail (error + escalation)
- B. Partial answer using allowed sources only
- C. Escalation required before execution

### This is critical:
Defines whether system is:
- strict (secure, predictable)
- permissive (risk of leakage)

---

## 4. 🔒 Writer Artifact Lifecycle
You decided:

> Separate writer/proposal store

### ❗ Question:
What is the **retention policy**?

- Persist indefinitely?
- Garbage-collect unpromoted artifacts?
- Versioned history always retained?

### Why:
This affects:
- storage growth
- auditability
- promotion traceability

---

## 5. 🔒 Multi-Agent Conflict Resolution Rule (NOT JUST TURN ORDER)
You defined sequence, but not conflict resolution.

### ❗ Question:
If:
- Local AI proposes X  
- ChatGPT rejects X  
- Local AI insists (based on retrieval evidence)

### What is the rule?

Options:
- A. ChatGPT wins (reasoning authority)
- B. Local AI wins (evidence authority)
- C. Force user arbitration (recommended)

### This must be explicit.

---

## 6. 🔒 EEO vs Hardware Boundary — Formal Rule (Not Examples)
You gave good examples, but system needs **deterministic rule**, not case-by-case.

### ❗ Question:
Define boundary as a rule:

Is it:

- **EEO = per-run, reversible, workload-scoped changes**
- **Hardware = host-level, persistent, or cross-run changes**

Confirm or refine this into a **formal invariant**.

---

## 7. 🔒 Relationship Promotion Requirement (Hard vs Conditional)
You proposed:

> GA5 / GA6 allowed, GA0 requires promotion

### ❗ Question:
Are **all persisted relationships required to be promoted**, or can GA5 links persist long-term?

Options:
- A. Only GA0 relationships are persisted long-term
- B. GA5/GA6 may persist but are explicitly non-authoritative
- C. Mixed with expiration rules

---

## 8. 🔒 HALT Behavior — System State After Halt
You defined halt types, but not system behavior.

### ❗ Question:
After a HALT:

- Is the system:
  - fully frozen?
  - partially operable (read-only)?
  - allowed to continue in non-authoritative subsystems?

### This determines:
- system resilience vs strictness

---

## 9. 🔒 Versioning — Authority of Version Source
You said versioning exists at multiple levels.

### ❗ Question:
What is the **source of truth for version identity**?

- Object carries full version context?
- Central version registry?
- Hybrid?

### Why:
Prevents version drift across subsystems.

---

## 10. 🔒 Determinism Envelope — Required Fields (Concrete)
You conceptually defined it, but not concretely.

### ❗ Question:
What fields are **mandatory for determinism hashing**?

Minimum candidates:
- file/content hash
- schema_version
- policy_snapshot_id
- evidence_snapshot_id
- model_hash
- embedding_model_version
- retrieval_set_id

### Need explicit list → no ambiguity

---

# 📊 SUMMARY

### Already LOCKED (good):
- Identity boundary ✅
- Routing enforcement direction ✅
- Retrieval partition philosophy ✅

### STILL NEED HARD LOCKS:
- VALIDATED schema
- Evidence binding structure
- Retrieval failure behavior
- Writer lifecycle
- Multi-agent conflict resolution
- EEO vs Hardware rule (formalized)
- Relationship persistence policy
- HALT system behavior
- Versioning authority model
- Determinism envelope fields

---

# 🧭 RECOMMENDED NEXT MOVE

Do NOT ask all of these at once.

You are operating correctly—**one lock at a time**.

We already locked **Identity (1)**.

👉 Next highest dependency:

```
2 — VALIDATED artifact schema
```

Because:
- it sits directly in promotion path
- everything else depends on it

---

If you want, I can:
- translate Question 2 into a **formal lock proposal immediately**,  
- or we can continue strict Q→Lock sequence.

Your call.