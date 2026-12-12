# PEIS — Formal Governance Lock Register

**Document class:** Historical governance register  
**Scope:** Governance locks recovered from the PEIS extracted conversation corpus  
**Recovery date:** 2026-12-11  
**Repository branch:** `main`  
**Status:** Recovered register; source-completeness gaps explicitly identified

> **Authority and provenance:** This register records the formal lock decisions that can be directly located in the extracted PEIS conversation exports. It does not invent missing lock text, silently promote proposals to binding decisions, or resolve differences between historical locks. The conversation exports remain the primary historical source for each lock's complete wording. This register is an index and recovery aid, not a replacement for those original decisions.

## 1. Recovery findings and limits

The available extracted conversation corpus contains explicit final lock text for Locks 8–18 and Lock 20. It also contains a proposed Lock 19, but the retrieved passage does not show a finalization or binding declaration.

The Project Index refers to earlier Locks 2, 4, 5, and 6, and describes their decisions, but the available exported conversations do not contain the original full lock artifacts for Locks 1–7. Their titles, exact wording, status, and complete requirements cannot be reliably reconstructed from those references alone.

Accordingly:

- Locks 8–18 and 20 are registered below as finalized/binding because their source conversations explicitly say so.
- Lock 19 is registered as proposed, not binding.
- Locks 1–7 are marked **source recovery required**.
- References to Locks 1–7 in later locks are retained as evidence that earlier decisions existed; they are not treated as sufficient source text to recreate those decisions.

## 2. Lock status summary

| Lock | Recovered title | Historical status | Primary source |
|---:|---|---|---|
| 1 | Not recovered | Unknown — source recovery required | Earlier source not located in available exports |
| 2 | Not recovered | Referenced as locked; full artifact unavailable | Project Index, lines 88 and 373 |
| 3 | Not recovered | Unknown — source recovery required | Earlier source not located in available exports |
| 4 | Hardware Boundary | Referenced as locked; full artifact unavailable | Project Index, line 1940; Lock 12 references it |
| 5 | Evidence Snapshot Granularity / evidence doctrine reference | Referenced as locked; full artifact unavailable | Project Index, line 66 |
| 6 | Relationship Object Creation Authority | Referenced as locked; full artifact unavailable | Project Index, line 174 |
| 7 | Stop-state algebra enforcement | Referenced as existing; full artifact unavailable | Planning Review, Lock 17 cross-reference |
| 8 | Identity Authority Boundary | Finalized and binding | Project Index, lines 273–365 |
| 9 | Validated Artifact Schema | Finalized and binding | Project Index, lines 651–845 |
| 10 | Evidence Binding Structure | Finalized and binding | Project Index, lines 1079–1233 |
| 11 | Retrieval Failure Behavior | Finalized and binding | Project Index, lines 1376–1790 |
| 12 | EEO vs Hardware / Platform Boundary | Finalized and binding | Project Index, lines 1798–2004 |
| 13 | HALT Behavior (Post-Failure System State) | Finalized and binding | Project Index, lines 2012–2219 |
| 14 | Determinism Envelope (Explicit Field Definition) | Finalized and binding | Project Index, lines 2227–2465 |
| 15 | Multi-Agent Operating Contract | Finalized and binding | Planning Review, lines 607–927 |
| 16 | Determinism Envelope (Concrete Fields) | Finalized and binding | Planning Review, lines 935–1181 |
| 17 | HALT System Behavior (Post-HALT Mode) | Finalized and binding | Planning Review, lines 1189–1418 |
| 18 | Multi-Agent Conflict Resolution | Finalized and binding | Planning Review, lines 1426–1693 |
| 19 | Artifact Store Location | Proposed; finalization not evidenced | Planning Review, line 2733 |
| 20 | Adjudicator Interface | Finalized / locked | Planning Review, lines 4021–4140 |

## 3. Recovered binding locks

### LOCK 8 — IDENTITY AUTHORITY BOUNDARY

**Source:** `extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md`, lines 273–365  
**Status:** LOCKED — FINALIZED AND BINDING  
**Scope:** Global; all subsystems.

**Binding rule:** Identity may become authoritative (GA0) only through explicit promotion. No subsystem may directly emit GA0 from raw corpus interpretation, retrieval, inference, or generated outputs.

**Required lifecycle:**

```
GA7 (generated)
→ GA6 (inferred)
→ VALIDATED (persisted validation artifact)
→ GA0 (authoritative identity)
```

Promotion validation must verify identity conflict resolution, authority correctness, evidence binding, schema compliance, and determinism-envelope consistency. Failure denies promotion. Any GA0 creation outside the permitted path is a system violation requiring HALT and escalation.

### LOCK 9 — VALIDATED ARTIFACT SCHEMA

**Source:** Project Index, lines 651–845  
**Status:** LOCKED — FINALIZED AND BINDING  
**Scope:** Promotion doctrine, evidence layer, and identity/policy/decision promotion.

**Binding rule:** VALIDATED is a persisted transition artifact, not an authority class. It is mandatory proof for promotion from GA6/GA7 to GA0/GA1/GA2. It enables promotion; it does not itself create authority.

**Required content includes:**

- deterministic validated-artifact ID
- source object ID and source authority class (GA6 or GA7)
- target authority class (GA0, GA1, or GA2)
- explicit validation checks and results
- primary and supplemental evidence snapshot bindings
- policy snapshot ID
- validator identity and type
- conflict-check result and conflict references
- validation timestamp and schema version
- source object version
- result status: VALID, INVALID, or REQUIRES_REVIEW

Evidence, policy, checks, conflict result, validator identity, and source version are mandatory. The artifact ID is derived from deterministic content, excluding timestamps. Promotion may proceed only when the referenced artifact is VALID and its source version and target class match.

### LOCK 10 — EVIDENCE BINDING STRUCTURE

**Source:** Project Index, lines 1079–1233  
**Status:** LOCKED — FINALIZED AND BINDING  
**Scope:** All evidence-bound artifacts, including validation, promotion, EEO, hardware, and future decision systems.

**Binding rule:** Every evidence-bound artifact must bind to exactly one primary evidence snapshot and zero or more explicitly ordered supplemental snapshots.

Canonical structure:

```json
{
  "evidence_binding": {
    "primary_snapshot_id": "ev_<id>",
    "supplemental_snapshot_ids": ["ev_<id_1>", "ev_<id_2>"]
  }
}
```

The primary snapshot is mandatory and is the canonical evidentiary anchor. Supplemental snapshots are optional, ordered, and cannot replace the primary. Supplemental ordering is chronological ascending by evidence timestamp, with deterministic snapshot ID as tie-breaker. Before hashing, normalize the supplemental list, remove duplicates, and ensure the primary is not repeated. Evidence binding is included in artifact identity, and its order is significant.

### LOCK 11 — RETRIEVAL FAILURE BEHAVIOR

**Source:** Project Index, lines 1376–1790  
**Status:** LOCKED — FINALIZED AND BINDING  
**Scope:** Query routing, retrieval, authority enforcement, and failure handling.

**Binding rule:**

- Authoritative or decision-bearing flows whose required sources/surfaces are disallowed or unavailable must HARD FAIL.
- Supporting or exploratory flows may return a RESTRICTED RESPONSE using only allowed sources, with the restriction and incompleteness explicitly declared.

Hard-fail flows include identity, policy, authoritative internal decisions, promotion, registry state, evidence-bound decisions, conflict resolution, and stop-state transitions. A hard fail stops execution, emits a retrieval-failure artifact, marks the result blocked/unresolved, and requires escalation for continuation. It must not substitute lower-authority sources, infer around missing evidence, or silently degrade.

Restricted responses must identify the restriction, mark the result incomplete/non-authoritative, and never imply complete coverage. Identical query analysis, authority requirements, policy, surface availability, and source eligibility must yield the same classification.

The final lock includes a retrieval-failure artifact shape with query-analysis ID, operation class, requested/allowed/disallowed surfaces, failure reason, HARD_FAIL status, policy snapshot, and timestamp.

### LOCK 12 — EEO VS HARDWARE / PLATFORM BOUNDARY

**Source:** Project Index, lines 1798–2004  
**Status:** LOCKED — FINALIZED AND BINDING  
**Scope:** Execution layer; EEO versus hardware/platform optimization.

**Binding rule:** Classification is determined by actual scope of effect and persistence.

- **EEO:** workload-scoped, per-run, reversible runtime configuration that does not persist outside the execution context or mutate host state.
- **Hardware/platform optimization:** host/OS-level, persistent or cross-run changes, multi-workload effects, system configuration, hardware/firmware/driver changes, or system-level privileges.

The lock classifies batch size, precision, checkpointing, device placement, dataloader workers, process-local CUDA environment variables, and process-local thread counts as EEO. GPU persistence mode, CPU governor, system NUMA policy, disk scheduler, kernel parameters, driver configuration, BIOS/firmware, and thermal/power limits are hardware/platform concerns.

EEO cannot mutate host state. Hardware changes are recommendation-first and approval-gated, never automatically executed. Borderline actions are classified by their actual execution scope.

### LOCK 13 — HALT BEHAVIOR (POST-FAILURE SYSTEM STATE)

**Source:** Project Index, lines 2012–2219  
**Status:** LOCKED — FINALIZED AND BINDING  
**Scope:** Termination layer, failure handling, and execution state.

**Binding rule:** HALT is a hard boundary indicating correctness, authority, or structural integrity cannot be guaranteed. Authoritative and decision-bearing execution must stop immediately.

**HALT types:**

- `HALT_CONFLICT`: unresolved conflict among authoritative identities, policies, or decisions.
- `HALT_STRUCTURAL`: schema violations, missing/invalid required artifacts, unsatisfied determinism, invalid evidence binding, or broken invariants.

During HALT, authoritative artifact creation/modification, promotion, EEO decisions, hardware procedures, registry updates, and automatic conflict resolution are prohibited. Read-only retrieval, GA6/GA7 Writer output, exploratory analysis, and read-only diagnostics may continue if explicitly marked non-authoritative, non-binding, and ineligible for promotion.

A persisted HALT artifact is mandatory. Resumption requires root-cause resolution, reconciliation/correction, a new evidence snapshot, and a new evaluation cycle. Attempts to perform authoritative work while halted are system violations and hard failures.

### LOCK 14 — DETERMINISM ENVELOPE (EXPLICIT FIELD DEFINITION)

**Source:** Project Index, lines 2227–2465  
**Status:** LOCKED — FINALIZED AND BINDING  
**Scope:** Artifact creation, identity generation, validation, promotion, and decision systems.

**Binding rule:** An artifact is deterministic only when all inputs influencing its creation are explicitly captured and identical. Any changed input requires a new artifact.

The canonical envelope contains:

- **input_fingerprint:** content hash, source object IDs, source object versions
- **environment:** schema version, policy snapshot ID, evidence binding
- **processing:** extractor binary hash, extractor configuration hash, processing pipeline version
- **model_context:** model hash (when used), embedding model version, advisory retrieval-set ID (when used)

Artifact identity derives from the normalized determinism envelope, artifact-specific content, and schema version. Timestamps, random values, and runtime-dependent ordering are excluded. Lists are deterministically ordered, duplicates removed, null/empty fields normalized, and evidence binding normalized under Lock 10. Missing or violated envelopes cause structural failure and HALT_STRUCTURAL.

### LOCK 15 — MULTI-AGENT OPERATING CONTRACT

**Source:** `extracted_chats/PEIS Planning Review_69ce7d11-082c-83e8-9523-b2bf00c68cb2.md`, lines 607–927  
**Status:** LOCKED — FINALIZED AND BINDING  
**Scope:** User, local AI/RAG, ChatGPT, and PEIS control plane.

**Binding roles:**

- **User:** final authority; may halt, override, approve, or reject. No subsystem may override the user.
- **Local AI:** memory/retrieval; retrieves artifacts, supplies context, and suggests grounded inputs. It cannot decide, create authoritative plans, bypass validation, or define identity/policy.
- **ChatGPT:** reasoning/adjudication; refines, critiques, resolves ambiguity, and performs bounded second-pass repair. It cannot execute, bypass validation, invent capabilities, or override PEIS validation.
- **PEIS control plane:** validation, capability legality, artifact generation, determinism, and stop-state enforcement.

**Default turn cycle:**

1. Local AI retrieves/suggests (unless retrieval is unnecessary).
2. ChatGPT refines/structures.
3. Local AI may provide additional context.
4. ChatGPT performs final critique/stabilization.
5. PEIS validates, accepts, or rejects.

The user saying “stop” immediately halts agent interaction and freezes state. Unresolved disagreement requires user arbitration; neither model wins and silent compromise is prohibited. Default budget is at most two turns per agent per cycle, followed by user escalation. Validation failure after repair, unresolved ambiguity/disagreement, unavailable required data, and conflict/HALT stop states require escalation.

Persist validated plans, failure/correction cases, escalation payloads, and decision artifacts. Ordinary conversation, intermediate suggestions, and raw reasoning traces remain ephemeral. No artifact may be created without validation, snapshot binding, and a determinism envelope. The lock states that artifacts are the only memory persisting across runs.

### LOCK 16 — DETERMINISM ENVELOPE (CONCRETE FIELDS)

**Source:** Planning Review, lines 935–1181  
**Status:** LOCKED — FINALIZED AND BINDING  
**Scope:** PEIS artifacts, planning, validation, execution, retrieval binding, and promotion.

**Binding rule:** Identical determinism-envelope fields and identical payload inputs mean the same evaluation; any changed field requires a new evaluation and artifact identity.

The planning/runtime envelope specifies:

- schema version
- evidence binding (primary and ordered supplemental snapshots)
- policy snapshot ID
- capability inventory snapshot ID
- prompt-pack version
- model identity (model name, model hash, provider)
- actual execution configuration (precision, batch size, device, gradient checkpointing) when model execution occurs
- retrieval context (retrieval-set ID, embedding-model version, top-k) when retrieval is used

Before hashing, fields must be present or explicitly null, evidence binding normalized under Lock 10, keys sorted, and implicit defaults prohibited. Artifact identity derives from the envelope and payload, excluding timestamps, logging metadata, and runtime-only diagnostics. Missing required bindings or unknown execution configuration cause failure.

### LOCK 17 — HALT SYSTEM BEHAVIOR (POST-HALT MODE)

**Source:** Planning Review, lines 1189–1418  
**Status:** LOCKED — FINALIZED AND BINDING  
**Scope:** All runtime behavior after HALT_CONFLICT or HALT_STRUCTURAL.

**Binding rule:** HALT is terminal and non-resumable within the current evaluation context. The system preserves state, prevents unsafe progression, remains inspectable, and requires explicit user action to continue.

Upon HALT, the system enters **HALT MODE**:

- execution and action dispatch disabled
- planning disabled within the halted context
- automatic retries, repair loops, and fallback recovery forbidden
- read-only artifact inspection, stored-data queries, history retrieval, and explanation allowed
- state mutation prohibited, except recording the HALT artifact itself

A persisted HALT record is mandatory. Exit requires explicit user intervention. Recovery creates a new evaluation context, new determinism envelope, and new artifact IDs; halted artifacts are never mutated or reused as the new context. Automatic resumption, downgrade of HALT, and hidden re-execution are forbidden.

### LOCK 18 — MULTI-AGENT CONFLICT RESOLUTION

**Source:** Planning Review, lines 1426–1693  
**Status:** LOCKED — FINALIZED AND BINDING  
**Scope:** Multi-agent interactions where Local AI, ChatGPT, or PEIS outputs disagree.

**Binding rule:** A conflict is an incompatibility that cannot be deterministically reconciled. Conflicts must be detected, formally represented, persisted, and resolved only by the user.

Conflict classes:

- structural
- semantic
- authority
- validation
- retrieval

Every conflict produces a conflict artifact containing a deterministic ID, conflict type, agents involved, outputs, summary/details, evidence binding, policy snapshot, determinism envelope, CONFLICT stop state, human-resolution requirement, and creation timestamp.

Detection occurs before validation finalization and before execution, after both agents have produced outputs. The system compares structure, legality, meaning where applicable, and evidence alignment. The user may select an output, modify it, request regeneration, or override both. The chosen resolution becomes new input and starts a new evaluation context; the existing conflict artifact is not mutated.

Automatic selection, heuristic merging, preference for either model, silent retries, suppressing conflicts, or executing under conflict are prohibited. Unresolved conflict blocks execution and requires user intervention.

### LOCK 20 — ADJUDICATOR INTERFACE

**Source:** Planning Review, lines 4021–4140  
**Status:** LOCKED  
**Scope:** Adjudicator contract; prevention of implementation drift in planning recovery.

**Binding rule:** The adjudicator is a constrained deterministic repair function, not a planner. It may repair toward validity but cannot expand scope or introduce capabilities outside the bound capability snapshot.

**Input:** A complete, authoritative, immutable escalation payload (`Dict[str, Any]`). The adjudicator must not fetch external data, modify the snapshot, or infer missing context.

**Output:** Strict JSON only, with exactly the required plan shape:

```json
{
  "objective": "string",
  "steps": [
    {
      "action_type": "string"
    }
  ]
}
```

Explanations, Markdown, comments, extra fields, partial JSON, and natural language are forbidden. Output must pass `validate_and_repair`; otherwise it is rejected as INVALID. Exactly one adjudication attempt is allowed; no retries or loops.

Permitted repairs include fixing JSON structure, fixing invalid fields, removing illegal actions, and adding missing required fields. Introducing a new capability or overriding policy is forbidden. The adjudicator repairs toward validity under constraints; it does not independently plan.

## 4. Proposed but not finalized

### LOCK 19 — ARTIFACT STORE LOCATION

**Source:** Planning Review, line 2733 and surrounding passage  
**Status:** PROPOSED — NOT VERIFIED AS FINALIZED OR BINDING

The proposed persistent location is:

```
data/planning_artifacts/
  validated_plans/
  failure_cases/
  correction_cases/
```

The stated rationale is that artifact storage should be outside `src/`, persistent, deterministic in path, and accessible to retrieval.

The conversation excerpt labels this “Proposed (correct)” and then proceeds to implementation discussion. The available passage does not contain a formal “LOCK 19 — FINALIZED AND BINDING” declaration. Do not treat it as a finalized governance lock until a final decision is recovered or explicitly reconfirmed.

## 5. Earlier locks requiring source recovery

The Project Index explicitly refers to Locks 2, 4, 5, and 6:

- Lock 2 is associated with VALIDATED state semantics and query routing.
- Lock 4 is referenced as the Hardware Boundary.
- Lock 5 is associated with evidence snapshot granularity / evidence doctrine.
- Lock 6 is associated with relationship object creation authority.

Planning Review also references Lock 7 as stop-state algebra enforcement.

However, the available extracted conversation corpus does not expose the original complete text for Locks 1–7. The register deliberately does not invent their titles or requirements. Recover the original source conversations/exports before treating those entries as a complete authoritative record.

## 6. Reconciliation flags — preserve, do not silently resolve

These are observable differences or overlaps in the historical lock set. They are not resolved by this register.

### 6.1 Lock 14 and Lock 16 — determinism envelope overlap

Both are explicitly finalized. Lock 14 defines a general envelope around input fingerprints, governance context, processing, and model context. Lock 16 defines concrete PEIS runtime/planning fields including capability snapshot, prompt-pack version, model identity, execution configuration, and retrieval context.

They overlap but are not textually identical. Preserve both. A future reconciliation should determine whether Lock 16 is a planning/runtime specialization of Lock 14, an extension, or a replacement. Do not discard either historical lock.

### 6.2 Lock 13 and Lock 17 — HALT behavior overlap

Both are explicitly finalized. Lock 13 defines HALT types, prohibited authoritative operations, restricted non-authoritative continuation, HALT artifact requirements, and resumption conditions. Lock 17 formalizes the post-HALT operating mode, including disabled planning/execution, read-only operations, explicit user recovery, and a new evaluation context.

Preserve both. Their relationship should be reconciled explicitly if a single canonical HALT specification is later produced.

### 6.3 Lock 15 and Lock 18 — disagreement and conflict handling

Lock 15 establishes user arbitration for unresolved disagreement and the multi-agent turn budget. Lock 18 formalizes conflict categories, conflict artifacts, detection, and user-only resolution. Lock 18 elaborates the conflict path without silently replacing Lock 15's overall role/turn contract.

### 6.4 Lock 19 — status ambiguity

The artifact-store path is discussed as a proposed lock and appears to have informed implementation. That does not, by itself, prove the proposal was formally finalized. Keep its status distinct until its final decision is recovered.

## 7. Repository implementation is not proof of lock documentation

Some lock requirements have implementation counterparts in the repository, but implementation presence does not replace the historical decision record. Conversely, a historical lock does not prove that the current code fully implements it.

This register is therefore a governance-provenance artifact. Implementation conformance must be assessed separately against current source code and tests.

## 8. Recovery completion criteria

This register can be considered historically complete only when:

1. Original full text and status evidence for Locks 1–7 have been recovered.
2. The final status of Lock 19 has been established.
3. Locks 8–18 and 20 remain traceable to their source conversation exports.
4. Any later amendments are recorded as separate, versioned decisions rather than silently rewriting historical locks.

---

**End of recovered governance lock register.**
