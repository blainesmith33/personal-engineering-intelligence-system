# PEIS — Planning Artifact Schema Specifications

**Document class:** Recovered artifact contract and schema specification  
**Version:** 1.0  
**Status:** Historical contracts recovered; formal schema coverage and implementation conformance incomplete  
**Scope:** Planning artifacts, identity, determinism, persistence, validation, and artifact lineage  
**Related architecture:** `docs/PLANNING_CONTROL_PLANE_ARCHITECTURE.md`

## 1. Purpose

This document consolidates the planning artifact contracts established in the PEIS historical design conversations and compares them with the current repository implementation.

It defines the intended meaning and minimum data contract for:

1. `ValidatedPlanEnvelope`
2. `PlanningFailureCase`
3. `PlanningCorrectionCase`
4. `CapabilityInventorySnapshot`
5. `PromptPackManifest`
6. `PlanningSessionSnapshot`
7. `PlanningEscalationPayload`
8. `ValidationReport`

It also records the cross-cutting determinism requirements that apply to planning artifacts.

**Important:** The historical conversation formally locked concrete JSON examples for the first three artifacts and a concrete field contract for the determinism envelope. It did not provide complete field-level JSON Schemas for every named artifact. Where the historical record names an artifact without defining every field, this document marks the fields as a proposed minimum contract or an unresolved schema decision. It does not represent inferred fields as historically locked.

## 2. Authority, terminology, and artifact boundaries

### 2.1 Authority order

Artifact interpretation follows this order:

1. PEIS core governance contracts, including authority, evidence, determinism, and stop-state rules.
2. Canonical capability registry and the immutable capability inventory snapshot derived from it.
3. Versioned plan/action schemas and policy snapshots.
4. The artifact contracts in this document.
5. Prompt packs and retrieved examples as instructional context only.

A stored artifact does not gain authority merely because it exists or is retrieved. Failure and correction examples are instructional. Model output is untrusted until PEIS validates it.

### 2.2 Planning draft versus canonical PlanRecord

The planning pipeline's compact model-facing plan shape is:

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

The repository's canonical `PlanRecord` is a separate PEIS governance/execution artifact. It includes its own record identity, subject and plan type, authority/evidence/determinism bindings, basis decision and stop state, typed `PlanStep` objects, summary, and human-authorization state.

Therefore:

- `ValidatedPlanEnvelope` records the validated output of the planning subsystem and the context in which it was accepted.
- `PlanRecord` is the canonical governed plan representation consumed by PEIS execution.
- A validated planning envelope is not, by itself, proof that a PlanRecord was built, authorized, or executed.

The conversion from a validated planning envelope into a canonical PlanRecord must be explicit and validated. The two schemas must not be silently conflated.

## 3. Cross-cutting determinism contract — Lock 16

Historical Lock 16 applies to all PEIS artifacts, planning, validation, execution, retrieval binding, and promotion.

### 3.1 Canonical envelope

The historically locked envelope shape is:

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

### 3.2 Field semantics

- `schema_version`: schema version for the determinism envelope.
- `evidence_binding`: required; includes one primary evidence snapshot and an ordered list of supplemental snapshot IDs.
- `policy_snapshot_id`: required; identifies the policy environment.
- `capability_inventory_snapshot_id`: required; identifies the frozen allowed-action set.
- `prompt_pack_version`: required; identifies the system prompt/role contract.
- `model_identity`: required; includes model name, model hash, and provider. The model hash must identify the weights, quantization, and runtime configuration sufficiently to distinguish materially different model execution environments.
- `execution_config`: required when model execution occurs; records actual runtime configuration, not merely intended configuration.
- `retrieval_context`: required when retrieval influences output; identifies the retrieval set, embedding model version, and top-k selection. Values may be explicitly null where the locked contract allows null.

### 3.3 Canonicalization and artifact identity

Before generating an artifact ID:

- all envelope fields must be present or explicitly null where permitted;
- evidence binding must be normalized under the applicable evidence contract;
- keys must be sorted;
- implicit defaults are prohibited;
- the artifact ID must be derived from the canonical determinism envelope and artifact payload;
- timestamps, logging metadata, and runtime-only diagnostics are excluded from identity.

Any change to a determinism-envelope input constitutes a new evaluation and must produce a new artifact identity.

### 3.4 Required consistency

The envelope's evidence and policy IDs must agree with the artifact's evidence/policy bindings. Its capability snapshot, prompt pack, model identity, execution configuration, and retrieval context must describe the actual inputs used.

A PlanningSessionSnapshot and a DeterminismEnvelope are related but distinct contracts. The session snapshot binds the planning environment; the determinism envelope binds all output-affecting evaluation inputs. One must not be substituted for the other.

## 4. Artifact 1 — ValidatedPlanEnvelope

<badge color="success">Historically locked artifact</badge>

### 4.1 Purpose

The canonical record of a plan draft that has passed PEIS planning validation. It preserves the accepted plan, validation result, session context, governance bindings, determinism envelope, and creation metadata.

### 4.2 Historically specified shape

```json
{
  "validated_plan_id": "vplan_<deterministic_id>",
  "plan": {
    "objective": "string",
    "steps": [
      {
        "action_type": "string",
        "parameters": {}
      }
    ]
  },
  "validation_result": {
    "status": "VALID | REPAIRED_VALID",
    "errors": [],
    "normalized_output": {}
  },
  "session_snapshot": {
    "capability_inventory_snapshot_id": "cap_<id>",
    "policy_snapshot_id": "pol_<id>",
    "prompt_pack_version": "pp_<id>",
    "model_identity": {}
  },
  "authority_binding": {},
  "evidence_binding": {},
  "determinism_envelope": {},
  "created_at_utc": "timestamp"
}
```

### 4.3 Field requirements

| Field | Requirement |
|---|---|
| `validated_plan_id` | Required; deterministic identity with `vplan_` prefix |
| `plan.objective` | Required non-empty string |
| `plan.steps` | Required ordered array of plan steps |
| `plan.steps[].action_type` | Required action identifier, checked against the bound capability snapshot |
| `plan.steps[].parameters` | Object; historical example includes it, but current compact validator does not yet define parameter semantics |
| `validation_result.status` | Exactly `VALID` or `REPAIRED_VALID` for an accepted envelope |
| `validation_result.errors` | Array; empty for clean validation, or structured/retained diagnostic information as specified by the validator contract |
| `validation_result.normalized_output` | Retained normalized representation used for acceptance |
| `session_snapshot` | Reference or embedded immutable snapshot context sufficient to identify the exact session |
| `authority_binding` | Required PEIS authority binding |
| `evidence_binding` | Required evidence binding |
| `determinism_envelope` | Required Lock 16 envelope |
| `created_at_utc` | Required UTC timestamp; excluded from deterministic identity |

### 4.4 Acceptance invariants

- The plan must have passed the current planning validator.
- Every action must be legal under the bound capability inventory snapshot.
- The plan must be bound to the immutable PlanningSessionSnapshot.
- Authority, evidence, policy, and determinism references must be internally consistent.
- The artifact must not imply execution or human authorization unless separately established by the corresponding PEIS records.
- The artifact ID must be derived from canonical payload plus determinism envelope, excluding timestamp/logging-only metadata.

## 5. Artifact 2 — PlanningFailureCase

<badge color="success">Historically locked artifact</badge>

### 5.1 Purpose

Preserves a rejected model draft and the evidence explaining why it failed validation. It supports audit, diagnosis, and carefully curated future grounding. It is never an authority source.

### 5.2 Historically specified shape

```json
{
  "failure_case_id": "pfail_<deterministic_id>",
  "raw_output": "string",
  "normalized_output": {},
  "validation_errors": [],
  "failure_type": "STRUCTURAL | LEGALITY | UNKNOWN_ACTION | SCHEMA",
  "session_snapshot": {},
  "evidence_binding": {},
  "policy_snapshot_id": "pol_<id>",
  "determinism_envelope": {},
  "created_at_utc": "timestamp"
}
```

### 5.3 Field requirements

| Field | Requirement |
|---|---|
| `failure_case_id` | Required deterministic identity with `pfail_` prefix |
| `raw_output` | Required exact raw model output; preserve as received |
| `normalized_output` | Parsed/normalized candidate when available; otherwise explicit null |
| `validation_errors` | Required array of machine-readable or consistently structured validation errors |
| `failure_type` | Required classification |
| `session_snapshot` | Required session context/reference |
| `evidence_binding` | Required evidence binding |
| `policy_snapshot_id` | Required policy reference |
| `determinism_envelope` | Required Lock 16 envelope |
| `created_at_utc` | Required UTC timestamp; excluded from identity |

### 5.4 Failure classification

Historical artifact schema names:

- `STRUCTURAL`
- `LEGALITY`
- `UNKNOWN_ACTION`
- `SCHEMA`

The current code additionally classifies an action-type-related failure as `UNKNOWN_ACTION`, schema-related text as `SCHEMA`, JSON-related text as `STRUCTURAL`, and other errors as `LEGALITY`. This heuristic classifier is an implementation detail, not a sufficient formal classification contract.

The formal schema must define the allowed enum and the deterministic mapping from validator error codes to each category. Unknown/unclassified failures must not be silently mislabeled.

### 5.5 Invariants

- Store the original raw output without mutation.
- Preserve normalized output and all validation errors where available.
- Bind the exact session, evidence, policy, capability inventory, model, prompt, and retrieval context.
- Never promote a failure case into authority or treat its content as an approved action.
- Failure artifacts may be retrieved only as instructional examples under the active corpus policy.

## 6. Artifact 3 — PlanningCorrectionCase

<badge color="success">Historically locked artifact</badge>

### 6.1 Purpose

Records a successful correction of a previously failed draft, including its provenance, corrected output, correction mechanism, validation result, and session/determinism context.

### 6.2 Historically specified shape

```json
{
  "correction_case_id": "pcorr_<deterministic_id>",
  "original_failure_id": "pfail_<id>",
  "original_output": "string",
  "corrected_output": {},
  "correction_type": "CHATGPT_ADJUDICATION",
  "diff_summary": "string",
  "validation_result": {
    "status": "REPAIRED_VALID",
    "errors": []
  },
  "session_snapshot": {},
  "evidence_binding": {},
  "policy_snapshot_id": "pol_<id>",
  "determinism_envelope": {},
  "created_at_utc": "timestamp"
}
```

### 6.3 Field requirements

| Field | Requirement |
|---|---|
| `correction_case_id` | Required deterministic identity with `pcorr_` prefix |
| `original_failure_id` | Required reference to the PlanningFailureCase being corrected |
| `original_output` | Required exact original failed draft |
| `corrected_output` | Required corrected structured output |
| `correction_type` | Required enumerated correction mechanism; historical locked value is `CHATGPT_ADJUDICATION` |
| `diff_summary` | Required explanation of the transformation, without replacing the original/corrected payloads |
| `validation_result.status` | Must represent accepted corrected output; historical example uses `REPAIRED_VALID` |
| `validation_result.errors` | Required array |
| `session_snapshot` | Required session context/reference |
| `evidence_binding` | Required evidence binding |
| `policy_snapshot_id` | Required policy reference |
| `determinism_envelope` | Required Lock 16 envelope |
| `created_at_utc` | Required UTC timestamp; excluded from identity |

### 6.4 Invariants

- `original_failure_id` must resolve to a persisted failure artifact.
- Original output must match the raw output in that failure artifact.
- Corrected output must have passed the same applicable PEIS validator under the declared session context.
- Correction must not introduce capabilities absent from the bound capability snapshot.
- Correction must not override policy, user intent, authority, evidence, or stop-state rules.
- The correction artifact is instructional; it does not itself authorize future execution.
- A correction is a new artifact with its own deterministic identity and lineage to the failed artifact.

## 7. Artifact 4 — CapabilityInventorySnapshot

<badge color="warning">Named and required; complete historical field schema not found</badge>

### 7.1 Purpose

An immutable, versioned snapshot of the capability registry's allowed action surface at planning-session startup. It is the authoritative planning-time source for action legality during that session.

### 7.2 Historically established requirements

- Built by enumerating registered PEIS capabilities at startup.
- Assigned a stable snapshot ID.
- Bound into the PlanningSessionSnapshot and Lock 16 DeterminismEnvelope.
- Used by generation constraints and validator legality checks.
- Held fixed for the session; not refreshed per user prompt.
- If the live registry changes during the session, mark the session stale and require a new snapshot.
- The CapabilityRegistry remains the source of truth; the snapshot freezes the registry view for reproducibility.

### 7.3 Minimum proposed schema (not a historical locked JSON schema)

```json
{
  "schema_version": 1,
  "artifact_type": "capability_inventory_snapshot",
  "capability_inventory_snapshot_id": "cap_<deterministic_id>",
  "created_at_utc": "timestamp",
  "registry_version": "string",
  "registry_content_hash": "sha256:<digest>",
  "capabilities": [
    {
      "action_type": "string",
      "capability_version": "string",
      "description": "string",
      "input_schema_ref": "string",
      "execution_policy_ref": "string"
    }
  ]
}
```

This is a recommended starting point for a future formal JSON Schema. Field names such as `registry_version`, `capability_version`, `input_schema_ref`, and `execution_policy_ref` were not all explicitly locked in the recovered historical conversation and must be reviewed against the actual CapabilityRegistry and capability definitions before adoption.

### 7.4 Required invariants

- Snapshot contents are immutable after creation.
- Snapshot identity is content-derived from a canonical representation of the registry view.
- Every action in the snapshot maps to a registered capability.
- The same snapshot ID must never refer to different capability content.
- The validator must use the session-bound snapshot, not silently query the live registry during validation.
- Registry drift invalidates the session snapshot for new planning.

## 8. Artifact 5 — PromptPackManifest

<badge color="warning">Named and required; complete historical field schema not found</badge>

### 8.1 Purpose

A versioned manifest identifying the exact prompt/role contract and its component files used for a planning session. It makes prompt behavior traceable and prevents silent drift.

### 8.2 Historically established requirements

- Prompt pack is versioned, not ad hoc.
- Its version is bound into PlanningSessionSnapshot and Lock 16 DeterminismEnvelope.
- It contains a system role contract, output schema instructions, capability constraints, and grounding/rendering rules.
- Prompt construction must be deterministic.
- Prompt text is subordinate to the schemas, policy, and allowed capability surface.
- A changed prompt pack version creates a new planning context/evaluation.

### 8.3 Minimum proposed schema (not a historical locked JSON schema)

```json
{
  "schema_version": 1,
  "artifact_type": "prompt_pack_manifest",
  "prompt_pack_version": "pp_<version>",
  "created_at_utc": "timestamp",
  "content_hash": "sha256:<digest>",
  "components": [
    {
      "name": "system_role",
      "path": "prompt_pack_v1/system_role.txt",
      "content_hash": "sha256:<digest>"
    },
    {
      "name": "output_contract",
      "path": "prompt_pack_v1/output_contract.txt",
      "content_hash": "sha256:<digest>"
    }
  ],
  "plan_schema_version": 1,
  "action_schema_version": 1
}
```

This is a proposed minimum, not a historically locked field-level schema. The final component list and file representation must be reconciled with the actual prompt pack implementation and repository layout.

### 8.4 Required invariants

- A prompt pack version identifies one immutable set of prompt components.
- Its content hash covers the exact component bytes and canonical manifest content, excluding timestamps.
- A prompt pack cannot expand the capability surface or override policy/schema constraints.
- The session snapshot and determinism envelope must reference the exact prompt pack version used.
- Any content change requires a new version and identity.

## 9. Artifact 6 — PlanningSessionSnapshot

### 9.1 Purpose

Binds a planning session to the exact immutable planning environment in force before any local-model draft is generated.

### 9.2 Current formal schema in repository

The repository contains `src/peis/planning/schemas/PlanningSessionSnapshotSchema_1.json`. It declares JSON Schema Draft 7, requires the fields below, and rejects additional properties at the top level and in nested `model` and `session` objects.

Required fields:

- `schema_version` — integer constant 1;
- `artifact_type` — constant `planning_session_snapshot`;
- `planning_session_snapshot_id` — non-empty string;
- `created_at_utc` — date-time string;
- `capability_inventory_snapshot_id`;
- `policy_snapshot_id`;
- `plan_schema_version` and `action_schema_version` — positive integers;
- `prompt_pack_version`;
- `grounding_corpus_version`;
- `curated_examples_set_id`;
- `correction_cases_set_id`;
- `model` object with required `provider` and `model_id`, optional nullable `model_revision` and `model_hash`;
- `session` object with required `session_id`, `startup_state_hash`, and `created_reason`; allowed reasons are `startup`, `startup_refresh`, and `stale_session_rebind`.

The schema is the only dedicated planning artifact JSON Schema currently present in the inspected planning schema directory.

### 9.3 Historical intended example

```json
{
  "schema_version": 1,
  "artifact_type": "planning_session_snapshot",
  "planning_session_snapshot_id": "pss_...",
  "created_at_utc": "2026-04-02T13:00:00Z",
  "capability_inventory_snapshot_id": "cis_...",
  "policy_snapshot_id": "pol_...",
  "plan_schema_version": 1,
  "action_schema_version": 1,
  "prompt_pack_version": "prompt_pack_v1",
  "grounding_corpus_version": "grounding_corpus_v1",
  "curated_examples_set_id": "examples_...",
  "correction_cases_set_id": "corrections_...",
  "model": {
    "provider": "ollama",
    "model_id": "qwen2.5:3b",
    "model_revision": null,
    "model_hash": null
  },
  "session": {
    "session_id": "sess_...",
    "startup_state_hash": "sha256_...",
    "created_reason": "startup"
  }
}
```

### 9.4 Implementation observations

The current `snapshot.py` builds the above basic object and derives a `pss_` ID from canonical JSON excluding the timestamp and ID. The current builder uses SHA-256 despite the helper name `_blake3_like_hash`.

The current snapshot JSON Schema and builder do not include a nested `determinism_envelope`; the planning runtime currently requires `session_snapshot["determinism_envelope"]`. This is a contract mismatch that must be resolved deliberately. Do not silently add fields to the strict schema or fabricate an envelope from incomplete data.

The builder also does not itself demonstrate that all referenced snapshots/manifests exist, are immutable, or match their declared content hashes.

## 10. Artifact 7 — PlanningEscalationPayload

### 10.1 Purpose

The immutable, explicit hand-off between the failed local draft/validator and the adjudicator. It must contain all context needed for one repair attempt and must not require the adjudicator to fetch external information or infer missing state.

### 10.2 Current implementation shape

The current `build_escalation_payload` returns:

- `artifact_type`: `planning_escalation_payload`;
- `failure_case_id`: optional reference;
- `planning_request`;
- `session_snapshot`;
- `raw_output`;
- `normalized_output`;
- `validation_errors`;
- `validation_status`;
- `determinism_envelope`.

### 10.3 Lock 20 adjudicator boundary

The adjudicator receives a complete `Dict[str, Any]` escalation payload. It must not:

- fetch external data;
- modify the snapshot;
- infer missing context;
- introduce new actions outside the capability snapshot;
- override policy or authority.

It returns only the strict plan JSON shape:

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

No markdown, explanations, comments, extra fields, partial JSON, or natural-language output are permitted. The result must pass `validate_and_repair` or be rejected. Exactly one adjudication attempt is permitted; no retry loop.

### 10.4 Lineage requirement

The escalation payload should carry the persisted `failure_case_id`, not a null placeholder, whenever the failure case has been persisted. The correction artifact must link to that same failure ID.

## 11. Artifact 8 — ValidationReport

### 11.1 Purpose

A structured, persistable record of the validator's decision and the evidence supporting it. Historical planning review explicitly identified the validator result as needing to become a structured artifact rather than remain procedural output.

### 11.2 Minimum contract recovered from history

The validator report must preserve:

- schema version;
- validation status/classification;
- errors;
- normalized output;
- relevant raw output reference or content;
- session snapshot reference;
- determinism envelope;
- capability/policy/schema versions used.

The design requires the result taxonomy:

- `VALID`
- `REPAIRED_VALID`
- `ESCALATE_CHATGPT`
- `HARD_FAIL`

The current validator returns only `VALID`, `REPAIRED_VALID`, or `INVALID`. The explicit distinction between escalation-eligible invalidity and hard failure is not yet implemented in the inspected validator.

### 11.3 Proposed minimum JSON shape

```json
{
  "schema_version": 1,
  "artifact_type": "planning_validation_report",
  "validation_report_id": "pval_<deterministic_id>",
  "status": "VALID | REPAIRED_VALID | ESCALATE_CHATGPT | HARD_FAIL",
  "errors": [],
  "normalized_output": {},
  "planning_session_snapshot_id": "pss_<id>",
  "determinism_envelope": {},
  "created_at_utc": "timestamp"
}
```

This is a proposed minimum schema. The exact validation error object shape and the rules mapping invalid conditions to `ESCALATE_CHATGPT` versus `HARD_FAIL` require a dedicated lock/schema decision.

## 12. Artifact persistence and storage contract — Lock 19

Historical Lock 19 fixes the planning artifact root at:

```text
data/planning_artifacts/
├── validated_plans/
├── failure_cases/
└── correction_cases/
```

The path is outside `src/`, persistent, deterministic, and available to retrieval.

Storage requirements:

- serialize canonical artifact payloads;
- derive IDs from canonical payload and determinism envelope;
- exclude timestamps and logging-only metadata from identity;
- preserve immutable artifact content;
- provide deterministic read/retrieval behavior;
- preserve cross-artifact references;
- reject malformed or incomplete artifacts rather than writing partial records.

The historical lock specifically fixes these three directories. Any additional artifact directories (snapshots, manifests, validation reports, escalation records) should be added through an explicit storage-layout extension rather than silently changing Lock 19.

## 13. Current repository implementation audit

This assessment is based on source inspection of the current default branch, not a claim of runtime test execution.

### 13.1 Present

| Item | Repository evidence | Finding |
|---|---|---|
| PlanningSessionSnapshot builder | `src/peis/planning/snapshot.py` | Present |
| PlanningSessionSnapshot JSON Schema | `src/peis/planning/schemas/PlanningSessionSnapshotSchema_1.json` | Present |
| Artifact store | `src/peis/planning/artifact_store.py` | Present |
| Validated-plan persistence | `ArtifactStore.write_validated_plan` | Present, simplified payload |
| Failure persistence | `ArtifactStore.write_failure_case` | Present, simplified payload |
| Correction persistence | `ArtifactStore.write_correction_case` | Present, simplified payload |
| Escalation payload builder | `src/peis/planning/escalation.py` | Present |
| Planning validator | `src/peis/planning/validate.py` | Present, partial taxonomy |
| Capability legality helper | `src/peis/planning/contracts.py` | Present, currently rebuilds live default registry |
| Retrieval over planning artifacts | `src/peis/planning/retrieval.py` | Present, basic deterministic selection |
| Planning draft pipeline | `src/peis/planning/pipeline.py` | Present |
| Adjudication recovery pipeline | `src/peis/planning/recover.py` | Present |

### 13.2 Material gaps

1. **No formal JSON Schemas for the three locked planning artifacts.** The only planning schema file found is the PlanningSessionSnapshot schema. ValidatedPlanEnvelope, PlanningFailureCase, and PlanningCorrectionCase are persisted as dictionaries without dedicated schema validation.
2. **No formal CapabilityInventorySnapshot schema or artifact builder was found** in the inspected planning module. `contracts.py` reconstructs the default live registry on demand and does not resolve allowed actions from a frozen snapshot.
3. **No PromptPackManifest schema or manifest artifact builder was found.** `PromptPackBuilder` accepts a prompt version string; it does not verify immutable component files or manifest content hashes.
4. **Snapshot/determinism mismatch.** The formal snapshot schema does not define the `determinism_envelope` field that the planning runtime and escalation code require. The snapshot builder does not create it.
5. **Incomplete binding of the session snapshot.** The draft path reads the prompt-pack version but does not demonstrate verification of all snapshot component IDs, schema versions, policy, model hash, capability inventory, or corpus version.
6. **Validated plan envelope is not fully materialized.** Current pipeline persistence stores `plan`, `validation_result`, `session_snapshot`, and `determinism_envelope`. It does not visibly include the historically required top-level authority/evidence bindings as separate fields.
7. **Failure artifact does not meet the locked shape.** Current pipeline writes raw output, normalized output, errors, failure type, session snapshot, and determinism envelope. The inspected payload does not explicitly include the required evidence binding and policy snapshot ID.
8. **Correction lineage can be broken.** The draft pipeline writes a failure case but does not retain the returned failure-case ID in its result. The recovery pipeline builds escalation with `failure_case_id=None`. Consequently, the correction writer may persist `original_failure_id: null`, contrary to the locked requirement that it link to the originating failure.
9. **Validation taxonomy is incomplete.** Current validator returns `VALID`, `REPAIRED_VALID`, or `INVALID`, not the locked four-way outcome classification.
10. **Artifact identity/storage semantics need hardening.** The current store computes a SHA-256 hash before adding the ID and timestamp, which is directionally consistent with excluding those metadata fields, but it mutates the caller's payload, lacks formal schema validation, and does not explicitly canonicalize/verify nested bindings against the Lock 16 envelope.
11. **No planning-specific test modules were found** in the current `src/peis/tests` tree. Existing tests cover core records/runtime and execution, but do not establish the artifact schema contracts end-to-end.
12. **Storage path is caller-supplied.** `ArtifactStore` accepts a base path; the class itself does not enforce Lock 19's canonical `data/planning_artifacts/` root.

### 13.3 Important distinction: repository code versus historical claims

The historical chat contains earlier statements that the planning loop was complete. The current repository source does show working components for drafting, validation, artifact writes, retrieval, and one-pass adjudication. However, the formal artifact schema and binding gaps above mean that the stronger locked artifact contracts are not fully demonstrated by the code currently inspected.

This document does not infer successful test execution from the presence of source files.

## 14. Required completion work

The implementation work should follow this order to preserve dependencies and avoid duplicate systems:

1. **Resolve the canonical schema contract.** Approve the exact JSON Schemas for ValidatedPlanEnvelope, PlanningFailureCase, PlanningCorrectionCase, CapabilityInventorySnapshot, PromptPackManifest, ValidationReport, and PlanningEscalationPayload.
2. **Resolve snapshot/envelope composition.** Decide whether the DeterminismEnvelope is embedded in PlanningSessionSnapshot, referenced separately, or assembled as a distinct evaluation artifact. Update the formal schema and builder together. Do not leave runtime requiring a field the schema forbids.
3. **Implement immutable capability snapshot creation and lookup.** Build once from CapabilityRegistry at startup; validate plans against the bound snapshot, not a fresh live registry.
4. **Implement PromptPackManifest and content verification.** Ensure the prompt version maps to immutable, hashed prompt components.
5. **Harden artifact store.** Validate every artifact against its JSON Schema; canonicalize identity inputs; avoid mutating caller-owned dictionaries; enforce the Lock 19 root; preserve immutable IDs and timestamps.
6. **Complete artifact payload bindings.** Include authority, evidence, policy, session snapshot, and determinism fields as required by each schema.
7. **Repair failure-to-correction lineage.** Return the failure artifact ID from the draft pipeline, pass it into the escalation payload, and require it in the correction case.
8. **Implement the four-way validator result taxonomy.** Define deterministic error classification and escalation eligibility versus hard-fail rules.
9. **Add planning artifact tests.** Cover schema validity, invalid fields, deterministic identity, timestamp exclusion, immutability, binding consistency, capability snapshot enforcement, and failure/correction lineage.
10. **Add end-to-end planning lifecycle tests.** Verify draft → validation → failure persistence → single adjudication → revalidation → correction/validated persistence, and hard failure after an invalid adjudication.

## 15. Acceptance criteria

The artifact contract is complete only when:

- every named artifact has a versioned formal schema;
- every persisted artifact validates against its schema before write and after read;
- deterministic IDs are derived from canonical payload and all output-affecting determinism inputs;
- timestamps and non-semantic diagnostics do not alter identity;
- all artifact references resolve to existing, immutable records;
- every planning artifact is bound to the correct session/evidence/policy/capability/model/prompt/retrieval context;
- capability legality is checked against the session's frozen snapshot;
- PromptPackManifest content hashes identify the exact prompt components used;
- each correction references its originating failure artifact;
- invalid adjudicator output cannot create a validated plan or correction case;
- Lock 19 storage layout is enforced;
- automated tests prove these requirements without depending on live model providers.

---

**End of recovered Planning Artifact Schema Specifications.**
