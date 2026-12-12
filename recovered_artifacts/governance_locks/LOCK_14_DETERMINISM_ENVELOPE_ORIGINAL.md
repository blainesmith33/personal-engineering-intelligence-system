<!-- Historical source: extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md, lines 2252-2465. Preserved as originally recorded. -->

# 🔒 LOCK 14 — DETERMINISM ENVELOPE (FINAL)

**STATUS:** LOCKED  
**SCOPE:** All artifact creation, identity generation, validation, promotion, and decision systems

---

## 🧭 CORE RULE

An artifact is deterministic **only if all inputs that influence its creation are explicitly captured and identical**.

> If any input changes → a new artifact MUST be produced.

No implicit inputs. No hidden state.

---

## 🧱 CANONICAL DETERMINISM ENVELOPE (MANDATORY)

Every artifact that is:

- evidence-bound  
- decision-bearing  
- promotable  
- identity-affecting  
- or reproducibility-critical  

must include the following envelope:

```json id="0j9s0r"
{
  "determinism_envelope": {
    "input_fingerprint": {
      "content_hash": "hash of authoritative input data",
      "source_object_ids": [],
      "source_object_versions": []
    },

    "environment": {
      "schema_version": "string",
      "policy_snapshot_id": "pol_<id>",
      "evidence_binding": {
        "primary_snapshot_id": "ev_<id>",
        "supplemental_snapshot_ids": []
      }
    },

    "processing": {
      "extractor_binary_hash": "string",
      "extractor_config_hash": "string",
      "processing_pipeline_version": "string"
    },

    "model_context": {
      "model_hash": "string",
      "embedding_model_version": "string",
      "advisory_retrieval_set_id": "string"
    }
  }
}
```

---

## 📌 REQUIRED FIELD SEMANTICS

### 1. input_fingerprint

Captures **what data was used**.

- `content_hash`  
  → canonical hash of input data (file bytes or normalized content)

- `source_object_ids`  
  → upstream object references

- `source_object_versions`  
  → exact versions used

---

### 2. environment

Captures **governance context**.

- `schema_version`  
- `policy_snapshot_id`  
- `evidence_binding` (LOCK 10)

This ensures:
- policy changes produce new artifacts  
- evidence changes produce new artifacts  

---

### 3. processing

Captures **how the data was processed**.

- `extractor_binary_hash`  
- `extractor_config_hash`  
- `processing_pipeline_version`  

Any change here → new artifact required

---

### 4. model_context

Captures **ML-dependent variability**.

- `model_hash` (if used)  
- `embedding_model_version`  
- `advisory_retrieval_set_id` (if retrieval used)

---

## 🔁 DETERMINISM GUARANTEE

Two artifacts are identical **iff**:

All fields in the determinism envelope are identical.

Otherwise:

→ artifacts MUST differ

---

## 🧮 HASHING RULE

Artifact identity (IDs) MUST be derived from:

- determinism_envelope (fully normalized)  
- artifact-specific content  
- schema version  

### Explicitly:

- no timestamps in hash inputs  
- no random values  
- no runtime-dependent ordering  

---

## 🔧 NORMALIZATION REQUIREMENTS

Before hashing:

- lists must be ordered deterministically  
- duplicates removed  
- null/empty fields normalized  
- evidence_binding normalized per LOCK 10  

---

## ⚠️ OPTIONAL FIELDS (CONDITIONAL)

These fields may be omitted **only if not applicable**:

- `model_hash` (non-ML artifacts)  
- `embedding_model_version`  
- `advisory_retrieval_set_id`  

### Rule:
If used → MUST be included  
If omitted → MUST be explicitly null or absent by schema rule

---

## 🚫 HARD PROHIBITIONS

The system must never:

- generate artifacts without a determinism envelope  
- reuse artifact IDs after any input change  
- include hidden inputs outside the envelope  
- allow implicit dependency on environment state  
- mutate artifacts in place  

---

## 🔗 CROSS-LOCK ALIGNMENT

This lock enforces:

- LOCK 8 — Identity requires promotion (version-bound)  
- LOCK 9 — VALIDATED artifact reproducibility  
- LOCK 10 — Evidence binding determinism  
- LOCK 11 — Retrieval determinism  
- LOCK 12 — EEO determinism  
- LOCK 13 — HALT integrity  

---

## 🧠 DOCTRINE

If you cannot reproduce it, it is not real.  
If you cannot explain it, it is not allowed.  
If you cannot hash it, it does not exist.

---

## 🔒 ENFORCEMENT RULE

Any artifact missing or violating determinism envelope:

→ **STRUCTURAL FAILURE → HALT_STRUCTURAL**

---

## ✅ STATUS

**LOCK 14 — FINALIZED AND BINDING**
