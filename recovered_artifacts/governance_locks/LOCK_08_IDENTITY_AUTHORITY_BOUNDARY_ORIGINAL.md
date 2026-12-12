<!-- Historical source: extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md, lines 273-369. Preserved as originally recorded. -->

# 🔒 LOCK 8 — IDENTITY AUTHORITY BOUNDARY (FINAL)

**STATUS:** LOCKED  
**SCOPE:** Global (applies to all subsystems)

---

## 🧭 RULE

**Identity may only become authoritative (GA0) through explicit promotion.**

No subsystem is permitted to directly emit GA0 from:
- raw corpus interpretation
- retrieval results
- inference
- generated outputs

---

## 🧱 ALLOWED PATH

All identity must follow this lifecycle:

```
GA7 (generated)
→ GA6 (inferred)
→ VALIDATED (persisted validation artifact)
→ GA0 (authoritative identity)
```

---

## 🚫 HARD PROHIBITIONS

The following are explicitly forbidden:

- Pipeline 1 creating GA0 directly  
- Registry ingest creating GA0 from structure alone  
- Retrieval defining identity  
- Writer outputs becoming identity without promotion  
- Inference bypassing validation  

---

## 🧪 VALIDATION REQUIREMENTS (FOR PROMOTION)

To promote to GA0, the system MUST verify:

- identity conflict resolution
- authority correctness
- evidence binding present
- schema compliance
- determinism envelope consistency

Failure in any → **promotion denied**

---

## 🧠 DESIGN INTENT (CLARIFICATION)

This lock enforces:

- **Structure-first identity, not retrieval-first**
- **Auditability of existence**
- **Prevention of identity explosion (e.g., 6,000+ false projects)**
- **Deterministic project counts**

---

## 🔗 SYSTEM IMPACT

This lock governs:

- Pipeline 1 (Knowledge Processing)
- Registry / Identity
- Writer subsystem
- Promotion engine
- Relationship model (indirectly)

---

## 📌 CONSEQUENCE

If any subsystem produces GA0 outside this path:

→ **SYSTEM VIOLATION**  
→ MUST halt and escalate

---

## ✅ STATUS

**LOCK 8 — FINALIZED AND BINDING**

---

# ▶️ NEXT STEP
