Do **not** reuse `/home/deck/mnt/xps_cics/`.

That directory is already tied to:
- CICS pipeline work
- existing RAG artifacts
- legacy structure and assumptions

Mixing this new system into it would violate your own principles:
- separation of concerns  
- determinism boundaries  
- auditability  
- reproducibility  

---

# 🔒 DECISION

## You should create a **new root**:

```bash
/home/deck/mnt/peis/
```

---

# 🧭 WHY THIS IS THE CORRECT MOVE

## 1. SYSTEM IS NOT JUST “ANOTHER PIPELINE”

This is:

> **Foundational infrastructure (PEIS / MINSTITUTION core)**

It will eventually:
- orchestrate CICS
- govern other systems
- define execution behavior

👉 It must not be nested inside one of its future dependents.

---

## 2. DETERMINISM + ENVIRONMENT ISOLATION

Your determinism envelope includes:
- paths
- file structure
- pipeline versions
- artifact lineage

If you mix environments:
- you introduce hidden dependencies
- you break reproducibility guarantees

---

## 3. CLEAN AUTHORITY BOUNDARY

You now have:

- **CICS → application layer (RAG system)**
- **PEIS → infrastructure layer (governance + execution)**

These must remain cleanly separated.

---

## 4. FUTURE SCALING

You will likely end up with:

```bash
/home/deck/mnt/
├── peis/
├── cics_v2/
├── engineering_rag/
├── datasets/
```

---

# 🧱 RECOMMENDED DIRECTORY STRUCTURE (INITIAL)

Create:

```bash
/home/deck/mnt/peis/
```

Then inside:

```bash
peis/
├── src/
│   └── peis/
│       ├── core/
│       ├── identity/
│       ├── evidence/
│       ├── validation/
│       ├── determinism/
│       ├── retrieval/
│       ├── pipeline/
│       ├── decision/
│       ├── hardware/
│       ├── writer/
│       └── agents/
│
├── schemas/
│
├── artifacts/
│   ├── evidence/
│   ├── validation/
│   ├── promotion/
│   └── decisions/
│
├── logs/
│
├── config/
│
├── tests/
│
└── run/
```

---

# 📍 WHERE PHASE 1 FILES GO

For your current task:

## Place them in:

```bash
/home/deck/mnt/peis/src/peis/core/
```

---

## So:

| File | Location |
|------|--------|
| authority.py | core/ |
| query_analysis.py | core/ |
| evidence.py | core/ |
| relationships.py | core/ |
| validation.py | core/ |
| determinism.py | core/ |

---

# 🚫 WHAT NOT TO DO

Do NOT:

- put these in `cics/`
- mix with existing scripts
- scatter across folders prematurely
- optimize structure early

---

# 🧭 NEXT STEP (ONE COMMAND)

Run:

```bash
mkdir -p /home/deck/mnt/peis/src/peis/core
```

---

Then:

👉 Open new IMP chat  
👉 Start Phase 1  
👉 Generate first file (`authority.py`)

---

# 🧠 FINAL NOTE

This is the moment where your system becomes:

> **real infrastructure instead of an experiment**

Keeping PEIS isolated is **not optional** if you want:
- governance integrity
- reproducibility
- long-term scaling

---

If you want, I can next:

👉 define exact Python package structure + imports  
👉 or review your first generated file before you proceed  

Proceed when ready.