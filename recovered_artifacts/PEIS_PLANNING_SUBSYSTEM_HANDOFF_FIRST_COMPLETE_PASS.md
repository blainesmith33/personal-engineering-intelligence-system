# PEIS PLANNING SUBSYSTEM — HAND-OFF

**STATUS: IMPLEMENTED (FIRST COMPLETE PASS)**

You have built a deterministic, governed planning control layer with:

## Core Flow (WORKING)

PlanningRequest
→ PlanningSessionSnapshot
→ Local Draft (qwen via Ollama HTTP)
→ Deterministic Validation (structure + legality)
→ Escalation Payload (on failure)
→ Adjudication (second-pass repair)
→ Revalidation
→ Final Validated Plan

## IMPLEMENTED COMPONENTS

### 1. Session Binding

**File**

`src/peis/planning/snapshot.py`

Defines PlanningSessionSnapshot

Binds:
- capability_inventory_snapshot_id
- policy_snapshot_id
- schema versions
- prompt pack version
- model identity

### 2. Draft Generation

**File**

`src/peis/planning/draft.py`

- Builds deterministic prompt
- Invokes local model via injected adapter
- Returns raw output (untrusted)

### 3. Validation (CRITICAL)

**File**

`src/peis/planning/validate.py`

Enforces:

**Structure**
- must be JSON object
- must have:
  - objective
  - steps[]
  - each step → action_type

**Strict schema**
- no unknown top-level fields
- no unknown step fields

**Capability legality**
- action_type must exist in registry

### 4. Capability Binding (REAL AUTHORITY)

**File**

`src/peis/planning/contracts.py`

Uses:
- CapabilityRegistry
- _register_default_capabilities

Source:
- `src/peis/execution/registry.py`
- `src/peis/execution/cli.py`

Planning legality == execution legality

### 5. Pipeline (Local Draft Path)

**File**

`src/peis/planning/pipeline.py`

draft → validate

returns:
- VALID / REPAIRED_VALID / INVALID
- escalation_required flag

### 6. Escalation Payload

**File**

`src/peis/planning/escalation.py`

Captures:
- raw draft
- normalized output
- validation errors
- session snapshot
- request

### 7. Adjudication Interface

**File**

`src/peis/planning/adjudicate.py`

Defines second-pass boundary

currently stubbed / injectable

### 8. Recovery Pipeline (FULL LOOP)

**File**

`src/peis/planning/recover.py`

Flow:

local draft
→ validate
→ if invalid:
    → build escalation payload
    → adjudicate once
    → revalidate
→ return final result or hard_fail

### 9. Ollama HTTP Adapter (REAL)

**File**

`src/peis/planning/ollama_adapter.py`

Uses:

POST /api/generate

Replaces subprocess CLI

Required for persistence + reuse

## VERIFIED BEHAVIOR

### Case 1 — Garbage Output (REAL TEST)

Model produced:

plan_draft + natural language steps

System:
- rejected structurally
- captured failure
- escalated
- repaired
- validated

### Case 2 — Illegal Action

run_tests → rejected

run_pytest → accepted

**Result**

System enforces:
- no hallucinated structure
- no hallucinated actions
- deterministic acceptance boundary

## CURRENT LIMITATIONS (INTENTIONAL)

These are not bugs, they are next work items:

### 1. No persistence layer

Currently:

no storage of:
- successful plans
- failed drafts
- correction cases

### 2. No retrieval grounding

qwen is not yet learning from:
- prior successes
- prior failures

### 3. Adjudicator not wired to ChatGPT

currently stubbed

interface exists

### 4. Capability snapshot not frozen

using default registry at runtime

not yet tied to snapshot ID deterministically

## WHAT MUST BE BUILT NEXT (STRICT ORDER)

### STEP 1 — Planning Artifact Store

Create:

`src/peis/planning/artifact_store.py`

Must persist:
- successful validated plans
- invalid drafts + validation errors
- adjudicated corrections

This becomes:

grounding corpus

### STEP 2 — Retrieval Layer

- load prior artifacts
- inject into draft prompt
- limit to curated + relevant examples

### STEP 3 — Replace Adjudicator Stub

wire ChatGPT as second-pass planner

input = escalation payload

output must pass validator

### STEP 4 — Capability Snapshot Binding

replace live registry call with:

snapshot-derived allowed actions

ensures determinism across sessions

### STEP 5 — Prompt Pack Versioning

versioned role contract

reproducible planning behavior

## FINAL STATE (AFTER NEXT STEPS)

System becomes:

- Persistent
- Grounded
- Deterministic
- Self-improving
- Minimal manual correction

## IMPORTANT RULES (DO NOT VIOLATE)

- Validator is the authority gate
- CapabilityRegistry is the only source of allowed actions
- No freeform execution ever
- No silent fallback
- No multi-pass repair loops (single-pass only)
- All decisions tied to session snapshot

**HAND-OFF COMPLETE**
