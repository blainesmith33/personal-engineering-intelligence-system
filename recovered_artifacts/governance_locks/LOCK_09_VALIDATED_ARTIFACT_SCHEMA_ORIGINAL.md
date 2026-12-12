<!-- Historical source: extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md, lines 651-845. Preserved as originally recorded. -->

# 🔒 LOCK 9 — VALIDATED ARTIFACT SCHEMA (FINAL)

**STATUS:** LOCKED  
**SCOPE:** Promotion Doctrine, Evidence Layer, Identity/Policy/Decision Promotion

Reference: fileciteturn2file0

---

## 🧭 CORE RULE

**VALIDATED is a persisted transition artifact, not an authority class.**

It is the **mandatory proof object** required for any promotion:

```
GA7 / GA6 → VALIDATED → GA0 / GA1 / GA2
```

No promotion may occur without a VALIDATED artifact.

---

## 🧱 PURPOSE

The VALIDATED artifact records, in a deterministic and auditable form:

- what was validated  
- against what evidence  
- under what policy  
- by what validator  
- with what result  
- at what version  

It does **not** create authority.  
It enables authority promotion.

---

## 🧾 MINIMUM SCHEMA (LOCKED)

```json
{
  "validated_artifact_id": "val_<deterministic_id>",
  "source_object_id": "string",
  "source_authority_class": "GA6 | GA7",
  "target_authority_class": "GA0 | GA1 | GA2",

  "validation_checks": [
    {
      "check_name": "string",
      "check_result": "PASS | FAIL | NOT_APPLICABLE",
      "details": "string"
    }
  ],

  "primary_evidence_snapshot_id": "ev_<id>",
  "supplemental_evidence_snapshot_ids": [],

  "policy_snapshot_id": "pol_<id>",

  "validator_identity": {
    "validator_type": "HUMAN | SYSTEM_RULE | HYBRID",
    "validator_id": "string"
  },

  "conflict_check_result": "PASS | FAIL",
  "conflict_refs": [],

  "validated_at_utc": "timestamp",
  "validation_schema_version": "string",

  "source_object_version": "string",
  "result_status": "VALID | INVALID | REQUIRES_REVIEW",

  "notes": "string"
}
```

---

## 📌 REQUIRED INVARIANTS

### 1. Source Constraints
- `source_authority_class ∈ {GA6, GA7}`
- Any other class → **hard fail**

---

### 2. Target Constraints
- `target_authority_class ∈ {GA0, GA1, GA2}`
- No ambiguity allowed

---

### 3. Evidence Binding
- `primary_evidence_snapshot_id` is **mandatory**
- `supplemental_evidence_snapshot_ids` is optional but:
  - ordered
  - strictly supplemental
  - cannot replace primary

---

### 4. Policy Binding
- `policy_snapshot_id` is **mandatory**
- Validation without policy context is invalid

---

### 5. Validation Checks
- `validation_checks[]` must exist
- No implicit validation
- Must explicitly encode all checks performed

---

### 6. Conflict Handling
- `conflict_check_result` is **mandatory**
- If FAIL → `conflict_refs[]` required

---

### 7. Result Semantics
- `VALID` → eligible for promotion  
- `INVALID` → promotion prohibited  
- `REQUIRES_REVIEW` → blocked pending human input  

---

### 8. Version Binding
- `source_object_version` is required  
- Validation applies to a **specific version**, not identity alone  

---

### 9. Validator Identity
- Must always be present  
- Anonymous validation is forbidden  

---

## 🔁 DETERMINISM RULE

The following inputs must produce an identical VALIDATED artifact:

- source_object_id  
- source_object_version  
- target_authority_class  
- evidence snapshot binding  
- policy_snapshot_id  
- validation_schema_version  
- validation_checks results  

### ID Rule:
`validated_artifact_id` MUST be derived from deterministic content (not timestamp)

---

## 🚫 HARD FAIL CONDITIONS

Validation must fail immediately if:

- source is not GA6/GA7  
- target is not GA0/GA1/GA2  
- evidence snapshot missing  
- policy snapshot missing  
- validation checks absent  
- conflict check omitted  
- validator identity missing  

---

## 🔗 PROMOTION DEPENDENCY (MANDATORY)

A promotion artifact may only exist if:

- it references a VALIDATED artifact  
- `result_status == VALID`  
- source version matches  
- target authority class matches  

---

## 🧠 DOCTRINE

Validation is not inferred.  
Validation is not assumed.  
Validation is a **persisted, reproducible, policy-bound artifact**.

---

## ✅ STATUS

**LOCK 9 — FINALIZED AND BINDING**
