<!-- Historical source: extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md, lines 1819-2004. Preserved as originally recorded. -->

# 🔒 LOCK 12 — EEO vs HARDWARE / PLATFORM BOUNDARY (FINAL)

**STATUS:** LOCKED  
**SCOPE:** Execution Layer — EEO Subsystem vs Hardware / Platform Optimization Subsystem

---

## 🧭 CORE RULE

The boundary between EEO and Hardware / Platform Optimization is defined by **scope of effect and persistence**.

### **EEO = workload-scoped, per-run, reversible execution configuration**

### **Hardware / Platform = host-scoped, cross-run or persistent system state**

---

## 🧱 FORMAL INVARIANT (BINDING)

### EEO may ONLY modify parameters that are:

- scoped to a single execution/run  
- reversible by changing run configuration  
- not persisted outside the execution context  
- not altering host/system state  
- not requiring elevated system privileges beyond runtime  

---

### Hardware / Platform Optimization governs anything that is:

- host-level or OS-level  
- persistent across runs  
- affecting multiple workloads  
- modifying system configuration or hardware behavior  
- requiring system-level privileges  
- interacting with firmware, drivers, or physical devices  

---

## 🔍 CLASSIFICATION RULE

For any action:

### If ALL are true:
- applies only to current run  
- reversible without system mutation  
- confined to process/runtime configuration  

→ **EEO**

---

### If ANY are true:
- persists beyond a run  
- affects host or multiple processes  
- changes OS, driver, firmware, or hardware state  
- modifies system scheduling, IO, memory, or device configuration  

→ **Hardware / Platform Optimization**

---

## 📊 CANONICAL MAPPING (LOCKED)

| Action Type | Classification |
|------------|----------------|
| Batch size | EEO |
| Precision mode (fp16/bf16/quant) | EEO |
| Gradient checkpointing | EEO |
| Model/device placement | EEO |
| Dataloader workers | EEO |
| Per-run CUDA env vars (non-persistent) | EEO |
| Thread count (process-local) | EEO |

---

| Action Type | Classification |
|------------|----------------|
| GPU persistence mode | Hardware |
| CPU governor / frequency scaling | Hardware |
| NUMA policy / pinning (system-level) | Hardware |
| Disk scheduler / IO tuning | Hardware |
| Kernel parameters (sysctl) | Hardware |
| Driver configuration | Hardware |
| BIOS / firmware changes | Hardware |
| Thermal / power limits | Hardware |

---

## ⚠️ BORDERLINE CASE RULE

If an action *can* be expressed as both:

- runtime-local configuration  
- and system-level configuration  

Then:

### → classify based on **actual execution scope**

Examples:

- CUDA env vars set **inside process** → EEO  
- CUDA env vars set globally/system-wide → Hardware  

- Thread count passed to runtime → EEO  
- Thread scheduling policy at OS level → Hardware  

---

## 🔐 APPROVAL MODEL INHERITANCE

### EEO Actions
- Governed by standard execution policy  
- Allowed under system decision-making (no hardware mutation)  
- No T3 authorization required  

---

### Hardware / Platform Actions
- Must follow LOCK 4 (Hardware Boundary)  
- Require explicit approval tiers  
- Default behavior:
  - Observe → Analyze → Recommend → Generate Procedure  
  - No execution without approval  

---

## 🔁 DETERMINISM REQUIREMENT

### EEO decisions must be:

- fully determined by:
  - evidence_snapshot_id  
  - policy_snapshot_id  
  - run configuration  
- reproducible between runs  

---

### Hardware recommendations must be:

- derived from evidence snapshots  
- deterministic given identical inputs  
- not auto-executed  

---

## 🚫 HARD PROHIBITIONS

The system must never:

- allow EEO to mutate host/system state  
- allow hardware subsystem to auto-execute changes  
- blur boundaries between runtime config and system config  
- perform implicit system-level tuning during execution  
- introduce mid-run auto-tuning  

---

## 🔗 DOCTRINAL ALIGNMENT

This lock enforces:

- “optimize execution, not hardware” mental model  
- strict separation of:
  - execution configuration
  - infrastructure control  
- approval-gated system mutation  
- deterministic, reproducible optimization  

---

## 🧠 FINAL DOCTRINE

EEO optimizes **how a run executes**.  
Hardware optimization governs **how the system behaves**.  

They must never overlap.

---

## ✅ STATUS

**LOCK 12 — FINALIZED AND BINDING**
