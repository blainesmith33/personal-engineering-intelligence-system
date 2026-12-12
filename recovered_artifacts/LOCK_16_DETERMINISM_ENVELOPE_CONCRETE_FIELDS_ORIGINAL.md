# LOCK 16 — DETERMINISM ENVELOPE (CONCRETE FIELDS) (FINAL)

**STATUS:** LOCKED  
**SCOPE:** All PEIS Artifacts, Planning, Validation, Execution, Retrieval Binding, Promotion

---

# CORE PRINCIPLE

A system output is **deterministic if and only if** all inputs within the determinism envelope are identical.

Any change to any field:

→ **constitutes a new evaluation**  
→ **must produce a new artifact identity**

---

# CANONICAL ENVELOPE (MANDATORY)

Every artifact MUST bind the following fields:

```json
{
  "determinism_envelope": {
    "schema_version": "string",
    "evidence_binding": {
      "primary_snapshot_id": "ev_<id>",
      "supplemental_snapshot_ids": []
    },
    "policy_snapshot_id": "pol_<id>",
    "capability_inventory_snapshot_id": "cap_<id>",
    "prompt_pack_version": "pp_<id>",
    "model_identity": {
      "model_name": "string",
      "model_hash": "string",
      "provider": "ollama | openai | etc"
    },
    "execution_config": {
      "precision": "fp16 | bf16 | 4bit | etc",
      "batch_size": "int",
      "device": "cpu | cuda:<id>",
      "gradient_checkpointing": "bool"
    },
    "retrieval_context": {
      "retrieval_set_id": "rs_<id> | null",
      "embedding_model_version": "string | null",
      "top_k": "int | null"
    }
  }
}
```

---

# REQUIRED FIELD SEMANTICS

## 1. schema_version
- Version of artifact schema
- Required for parsing + compatibility
- Any change → new evaluation

## 2. evidence_binding (LOCK 10)
- REQUIRED
- Includes:
  - primary_snapshot_id
  - ordered supplemental_snapshot_ids

## 3. policy_snapshot_id
- REQUIRED
- Defines rule environment under which decision occurred

## 4. capability_inventory_snapshot_id
- REQUIRED
- Frozen set of allowed actions
- Prevents runtime drift

## 5. prompt_pack_version
- REQUIRED
- Version of system prompt / role contract
- Ensures consistent model behavior

## 6. model_identity

REQUIRED

### Fields:
- model_name
- model_hash
- provider

### Rule:

model_hash must uniquely identify:
- weights
- quantization
- runtime configuration

## 7. execution_config (EEO-bound)

REQUIRED if model execution occurs

Captures:
- precision
- batch size
- device
- checkpointing

Rule:

Must reflect **actual runtime configuration**, not intended config

## 8. retrieval_context

REQUIRED if retrieval is used

Fields:
- retrieval_set_id
- embedding_model_version
- top_k

Rule:

If retrieval influences output → MUST be included

---

# CANONICALIZATION RULE (PRE-HASH)

Before artifact ID generation:

- all fields must be present or explicitly null
- evidence_binding must be normalized (LOCK 10)
- keys must be sorted
- no implicit defaults allowed

---

# HASHING RULE (IDENTITY)

Artifact ID MUST be derived from:

- determinism_envelope
- payload content

Excludes:
- timestamps
- logging metadata
- runtime-only diagnostics

---

# EQUALITY RULE

Two evaluations are identical iff:

- all envelope fields match exactly
- payload inputs match

Otherwise:

→ new artifact required

---

# HARD FAIL CONDITIONS

System must fail if:

- required field missing
- evidence_binding incomplete
- capability snapshot missing
- prompt version missing
- model_identity incomplete
- retrieval used but not bound
- execution config unknown

---

# RELATION TO OTHER LOCKS

This lock enforces:

- LOCK 8 (identity promotion determinism)
- LOCK 9 (validated artifact reproducibility)
- LOCK 10 (evidence binding structure)
- LOCK 11 (retrieval determinism)
- LOCK 12 (EEO boundary)
- LOCK 15 (multi-agent consistency)

---

# DOCTRINE

There is no “same run” unless the envelope is identical.

There is no “minor difference.”

There is only:

- identical → same artifact
- different → new artifact

---

**LOCK 16 — FINALIZED AND BINDING**
