<!-- Historical source: extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md, lines 1079-1233. Preserved as originally recorded. -->

# 🔒 LOCK 10 — EVIDENCE BINDING STRUCTURE (FINAL)

**STATUS:** LOCKED  
**SCOPE:** All evidence-bound artifacts (validation, promotion, EEO, hardware, future decision systems)

Reference: fileciteturn3file0

---

## 🧭 CORE PRINCIPLE

A decision or artifact must never bind to ambiguous or implicit evidence.

It must bind to:

- **exactly one primary evidence snapshot**
- **zero or more ordered supplemental evidence snapshots**

---

## 🧱 CANONICAL STRUCTURE (MANDATORY)

```json
{
  "evidence_binding": {
    "primary_snapshot_id": "ev_<id>",
    "supplemental_snapshot_ids": [
      "ev_<id_1>",
      "ev_<id_2>"
    ]
  }
}
```

---

## 📌 REQUIRED SEMANTICS

### 1. Primary Snapshot
- **Required**
- Represents the **canonical evidentiary anchor**
- Defines: *“what this decision is about”*
- Exactly one per artifact

---

### 2. Supplemental Snapshots
- Optional
- Provide **comparative or supporting context**
- Must:
  - be explicitly listed
  - be ordered
  - never replace the primary

---

## 🔢 ORDERING RULE (DETERMINISTIC)

`supplemental_snapshot_ids[]` must be:

1. Sorted **chronologically ascending (by evidence timestamp)**
2. Tie-breaker: **deterministic snapshot ID**

No arbitrary ordering permitted.

---

## 🔁 CANONICALIZATION RULE (PRE-HASH)

Before artifact ID generation:

- Primary must exist
- Supplemental list must be normalized
- Remove duplicates
- Ensure primary is NOT in supplemental

### Violations:
- Primary duplicated in supplemental → **hard fail**
- Unnormalized order → **invalid state**

---

## 🧮 HASH INCLUSION RULE

Artifact identity MUST include:

- `primary_snapshot_id`
- **ordered** `supplemental_snapshot_ids[]`

Order is significant and must be preserved.

---

## 🔗 APPLICATION (MANDATORY)

This structure is required for:

- VALIDATED artifacts  
- Promotion artifacts  
- EEO decision artifacts  
- Hardware/platform recommendation artifacts  
- Any future evidence-bound artifact  

---

## ⚖️ COMPARISON DOCTRINE

The system must always distinguish:

- **Primary evidence** → subject of the decision  
- **Supplemental evidence** → comparative/support context  

No ambiguity allowed.

---

## 🔁 DETERMINISM RULE

Given identical:

- primary snapshot  
- normalized supplemental snapshots  
- policy snapshot  
- source object + version  
- schema version  

→ artifact output must be identical

---

## 🚫 HARD FAIL CONDITIONS

An artifact must fail if:

- primary snapshot is missing  
- supplemental contains primary  
- supplemental ordering is not canonicalized  
- duplicate evidence persists post-normalization  
- artifact claims evidence grounding without binding  

No fallback behavior allowed.

---

## 🧠 DOCTRINE

Every decision has a single canonical evidentiary anchor.  
All additional evidence is explicit, ordered, and secondary.  
No decision may exist without a defined evidence context.

---

## ✅ STATUS

**LOCK 10 — FINALIZED AND BINDING**
