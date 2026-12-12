# PEIS — Planning Artifact Persistence, Corpus, and Retrieval Lifecycle

**Document class:** Recovered persistence architecture and retrieval lifecycle specification  
**Version:** 1.0  
**Status:** Historical persistence requirements recovered; storage-layout lock status preserved as proposed; implementation conformance assessed from current source  
**Scope:** Planning state persistence, immutable artifacts, corpus organization, retrieval, cross-session reuse, and the operational/behavioral/learning persistence model  
**Related documents:**
- `docs/PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md`
- `docs/PLANNING_CONTROL_PLANE_ARCHITECTURE.md`
- `docs/FORMAL_GOVERNANCE_LOCK_REGISTER.md`
- `docs/MULTI_AGENT_OPERATING_AND_CONFLICT_RESOLUTION_CONTRACT.md`
**Primary historical sources:**
- `extracted_chats/PEIS Environment Design_69c9e242-3c84-83e8-892b-6d71f5fdb7b9.md`
- `extracted_chats/PEIS Planning Review_69ce7d11-082c-83e8-9523-b2bf00c68cb2.md`
- `extracted_chats/PEIS - IMP_69c96f01-a78c-83e8-8dc6-56418406f6f4.md`
- `extracted_chats/PEIS - IMP cont a_69c9a38e-4114-83e8-87f4-5f888dce02a6.md`
- `extracted_chats/PEIS Implementation Query_69dbea64-f368-83e8-b037-983664f8ee5d.md`

---

## 1. Purpose and relationship to the schema specification

The planning artifact schema specification defines what individual planning artifacts contain. This document defines how those artifacts and their supporting control data participate in a durable planning environment.

It is intentionally complementary:

- **Schema specification:** artifact types, fields, bindings, invariants, and deterministic identity requirements.
- **This lifecycle specification:** what persists, where the logical data belongs, how artifacts are written/read/reused, how retrieval is grounded, and how cross-session continuity is reconstructed.

This document does not redefine the schemas in `PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md`, nor does it silently promote proposed Lock 19 storage details into a finalized governance lock.

The original objective was not simply to save model output. It was to create a reusable, governed planning substrate so the local model could receive grounded context from prior validated plans and correction examples instead of relying on conversational memory or repeated manual restatement.

## 2. Core persistence doctrine

The durable planning system is:

> Artifact set + versioned control context + deterministic runtime + governed retrieval.

A successful chat is not the system's memory. Persisted, versioned, validated artifacts are.

The persistence architecture must support three distinct forms of continuity:

1. Operational persistence.
2. Behavioral persistence.
3. Learning persistence.

These are separate concerns and must not be collapsed into one undifferentiated history directory.

## 3. Three levels of persistence

### 3.1 Operational persistence

**Purpose:** reconstruct the planning environment and its authoritative state across process restarts and sessions.

Operational persistence includes the durable control artifacts and references needed to establish a planning session:

- PlanningSessionSnapshot records;
- capability inventory snapshots;
- policy snapshots or immutable policy references;
- plan and action schema versions;
- prompt-pack manifests and exact prompt component versions;
- grounding corpus manifests and version identifiers;
- model identity and revision/hash metadata;
- deterministic startup/environment state required by the applicable envelope.

The runtime must be able to resolve every referenced component and verify that its identity/content matches the reference before planning begins.

A snapshot is not valid merely because its JSON parses. Its referenced artifacts must exist, be immutable, and match their expected identity and version.

**Invariant:** no local-model planning begins without a valid PlanningSessionSnapshot and all required bound inputs being resolvable.

### 3.2 Behavioral persistence

**Purpose:** preserve how the planning system is instructed and constrained, independent of transient conversational wording.

Behavioral persistence includes:

- versioned prompt packs;
- role and authority contracts;
- output-format contracts;
- canonical planning/action schemas;
- policy definitions and versions;
- capability definitions and frozen allowed-action inventories;
- deterministic orchestration policy/configuration.

A prompt version string alone is not enough to prove which prompt was used. The version must resolve to a manifest that identifies the actual immutable prompt components and their content hashes.

Likewise, a capability snapshot ID must resolve to the exact frozen allowed-action set used for validation. Rebuilding a live registry during a later run is not equivalent to using the original session snapshot.

**Invariant:** changing a behavior-affecting prompt, schema, policy, capability inventory, model identity, or relevant configuration creates a new version/binding and therefore a new evaluation context under the determinism contract.

### 3.3 Learning persistence

**Purpose:** make future local-model drafts better grounded using prior PEIS outcomes without turning historical examples into authority.

Learning persistence includes:

- validated plans;
- planning failure cases;
- adjudicated correction cases;
- curated example-set manifests;
- retrieval-set/version references;
- explicit relationships between failures and their corrections.

These artifacts are instructional examples. They can show the model what has previously passed, what failed, and how a failure was corrected. They do not define policy, expand capabilities, authorize actions, or override canonical schemas.

**Invariant:** retrieval may condition a draft, but only the current session's bound schema, policy, capability snapshot, validator, and authority rules determine whether that draft is valid.

## 4. Logical corpus organization

The historical Environment Design conversation proposed a dedicated planning environment with separate snapshot, corpus, runtime, and log areas. The following is a normalized logical organization of that proposal, not a claim that every directory has already been created or that Lock 19 finalized this entire tree.

```text
peis_planning_env/
├── snapshots/
│   ├── capability_inventory/
│   ├── policy/
│   ├── grounding/
│   ├── prompt_packs/
│   └── session/
├── corpus/
│   ├── canonical/
│   │   ├── schemas/
│   │   ├── capability_inventory/
│   │   ├── policy/
│   │   └── prompt_pack/
│   ├── examples/
│   │   ├── valid_plans/
│   │   ├── failure_cases/
│   │   └── correction_cases/
│   └── retrieval_index/
├── runtime/
│   ├── requests/
│   ├── drafts/
│   ├── repaired/
│   ├── escalations/
│   └── validated/
└── logs/
```

The logical partitions have distinct meanings:

| Partition | Content | Authority |
|---|---|---|
| Canonical schemas | Plan/action/artifact schemas | Governing contract |
| Capability inventory | Frozen allowed actions | Governing contract |
| Policy | Versioned policy context | Governing contract |
| Prompt pack | Versioned role and output instructions | Behavioral control |
| Snapshots | Immutable session/context bindings | Context binding |
| Validated examples | Previously accepted plans | Instructional only |
| Failure examples | Failed drafts and validation errors | Instructional only |
| Correction examples | Failure-to-correction examples | Instructional only |
| Retrieval index | Search/selection support over approved corpus | No independent authority |
| Runtime records | Request/draft/escalation/validation lifecycle data | Depends on artifact type and validation |
| Logs | Diagnostics and operational events | Non-authoritative |

### 4.1 Historical Lock 19 path

The Planning Review records this proposal:

```text
data/planning_artifacts/
├── validated_plans/
├── failure_cases/
└── correction_cases/
```

The proposal states that the path should be outside `src/`, persistent, deterministic, and accessible to retrieval.

However, the Formal Governance Lock Register correctly records Lock 19 as **proposed; finalization not evidenced**. The three-directory path is therefore a strong historical proposal, not a binding finalized lock.

The existing `ArtifactStore` accepts a caller-supplied base path and does not enforce this location. Do not silently hard-code the proposed path and claim Lock 19 is finalized. Confirm the canonical deployment root and finalize the storage-location decision before treating it as mandatory.

### 4.2 Storage backend boundary

The historical requirements establish the logical persistence model and proposed filesystem layout. They do not conclusively lock a database technology or require a particular database engine.

A filesystem-backed JSON store is the current implementation. Any future move to SQLite, another database, or object storage must preserve the same artifact identity, immutability, lineage, validation, and deterministic retrieval semantics.

The storage backend is an implementation detail; the artifact contracts are not.

## 5. Artifact lifecycle

A planning artifact moves through a governed lifecycle. A model response is not automatically a persisted learning example.

### 5.1 Request and session binding

1. Receive and normalize the user's planning request.
2. Resolve the applicable canonical schemas, policy, capability inventory, prompt pack, grounding corpus, and model identity.
3. Verify that each referenced component exists and matches its immutable ID/hash/version.
4. Build or resolve the PlanningSessionSnapshot.
5. Bind the complete determinism context.
6. Reject planning if required context is missing, stale, contradictory, or unverifiable.

The snapshot is the session's context anchor. Later artifact records must reference the snapshot used for their creation.

### 5.2 Draft and validation

1. Build a deterministic grounding package from approved sources.
2. Generate a local-model draft.
3. Treat the draft as untrusted.
4. Validate structure, schema, capability legality, and all applicable policy/authority constraints.
5. Produce a structured ValidationReport under the validation contract.
6. Classify the result using the defined validation taxonomy.

A raw draft may be retained as evidence within a PlanningFailureCase, but it must not be promoted into the authoritative validated-plan corpus.

### 5.3 Successful planning outcome

When validation returns `VALID` or `REPAIRED_VALID`:

1. Construct the complete ValidatedPlanEnvelope.
2. Bind the session snapshot, evidence, policy, authority, and determinism context required by its schema.
3. Validate the artifact against its formal schema.
4. Derive its deterministic identity from canonical identity inputs.
5. Persist it immutably.
6. Make it eligible for retrieval only after successful persistence and verification.

The validated-plan artifact is instructional for future drafting. Its existence does not automatically authorize execution in a later session.

### 5.4 Failed planning outcome

When the local draft is invalid:

1. Construct a PlanningFailureCase containing the raw output, normalized output where available, validation errors, failure classification, session binding, and required determinism/evidence/policy references.
2. Validate and persist the failure artifact.
3. Capture the returned `failure_case_id`.
4. If the contract permits adjudication, build the complete escalation payload with that exact failure ID.
5. Do not lose the failure ID between pipeline stages.

If the failure is a hard failure, prohibited condition, or otherwise not eligible for adjudication, do not call the adjudicator.

### 5.5 Adjudication and correction outcome

Lock 20 defines the adjudicator as a deterministic repair function, not a planner:

- one adjudication attempt;
- complete immutable escalation input;
- no external retrieval or context invention;
- no scope expansion or new capabilities;
- strict output shape;
- mandatory PEIS revalidation;
- invalid output is rejected.

When adjudication succeeds:

1. Persist a PlanningCorrectionCase.
2. Set `original_failure_id` to the exact persisted failure ID.
3. Preserve original and corrected outputs.
4. Record correction type, diff summary, validation result, session/context bindings, and determinism envelope.
5. Persist the resulting ValidatedPlanEnvelope separately.
6. Keep the original failure artifact unchanged.

A correction is not a replacement of the failed record. It is a new immutable artifact linked to it.

### 5.6 Retrieval eligibility

An artifact is eligible for retrieval only when:

- it is present in the approved corpus;
- its artifact type and schema are recognized;
- its content and deterministic identity verify;
- its required context bindings resolve;
- its classification permits the intended use;
- it has not been excluded, quarantined, or superseded under an explicit corpus policy.

Failure and correction examples may be instructional. They never become policy or capability authority.

## 6. Artifact identity, immutability, and lineage

### 6.1 Deterministic identity

Lock 16 governs artifact identity. Identity must bind the canonical artifact payload and all output-affecting determinism inputs.

For planning artifacts, relevant inputs include as applicable:

- schema version;
- evidence binding;
- policy snapshot ID;
- capability inventory snapshot ID;
- prompt-pack version;
- model name, hash, and provider;
- execution configuration;
- retrieval-set ID, embedding-model version, and retrieval parameters;
- artifact-specific canonical payload.

Timestamps and logging-only metadata do not alter identity.

Canonicalization must be explicit and stable. It must not rely on filesystem iteration order, dictionary insertion accidents, current wall-clock time, random IDs, or implicit defaults.

Any change to an output-affecting input constitutes a new evaluation and produces a new artifact identity.

### 6.2 Immutability

Once persisted, an artifact is immutable.

The store must not:

- rewrite an artifact under the same ID with different content;
- silently overwrite a prior artifact on an ID collision;
- mutate caller-owned payload objects while adding metadata;
- modify historical failure records when a correction is created;
- modify historical correction records when a later plan is created;
- silently replace a snapshot or manifest referenced by an earlier evaluation.

If the same deterministic ID is submitted again:

- if the canonical content is identical, the store may treat the write as idempotent and return the existing ID;
- if the canonical content differs, the store must reject the write as an identity collision/integrity failure.

### 6.3 Cross-artifact lineage

The minimum planning lineage is:

```text
PlanningSessionSnapshot
        |
        v
   DraftPlan
        |
        v
  ValidationReport
        |
        +--------------------+
        |                    |
      VALID                INVALID
        |                    |
        v                    v
ValidatedPlanEnvelope  PlanningFailureCase
                             |
                             v
                    PlanningEscalationPayload
                             |
                             v
                       Adjudicator
                             |
                             v
                    PEIS Revalidation
                             |
                  +----------+----------+
                  |                     |
                VALID                 INVALID
                  |                     |
                  v                     v
          PlanningCorrectionCase     HARD_FAIL
                  |
                  v
         ValidatedPlanEnvelope
```

The correction artifact must reference the original failure artifact. Both the correction and resulting validated plan must remain traceable to the same evaluation context, subject to any explicitly new evaluation required by changed inputs.

Every reference must resolve to an existing artifact of the expected type. A dangling or type-mismatched reference is an integrity failure, not a harmless missing optional field.

### 6.4 Atomicity and crash safety

The historical corpus establishes durable persistence and immutable artifacts but does not appear to finalize a specific filesystem atomic-write algorithm.

As an implementation requirement, a filesystem backend should avoid exposing partially written JSON as a completed artifact. A safe write should serialize and validate the complete artifact before publishing it, write to a temporary file in the destination filesystem, flush as required by the durability target, and atomically publish the final path. The store must define how it handles interrupted writes and stale temporary files.

This is an implementation recommendation derived from the durability requirement, not a separately recovered historical lock.

## 7. Retrieval corpus design

Retrieval is a context-construction service. It is not an authority source and must not be treated as a general-purpose memory dump.

### 7.1 Three corpus partitions

The historical Environment Design specifies three distinct corpus partitions:

**A. Authoritative canonical inputs**
- plan schema;
- action schema;
- capability inventory snapshot;
- current policy snapshot;
- prompt-pack metadata.

**B. Instructional examples**
- validated plans;
- correction examples;
- failure examples.

**C. Session-relevant examples**
- a small subset of recent or otherwise relevant successful plans selected for the current request class.

Canonical inputs govern. Instructional examples inform. Session-relevant examples are selected from the approved instructional corpus; they do not create a new authority layer.

### 7.2 Retrieval selection

The historical retrieval principle is:

> Prefer exact-match and type-based retrieval over semantic sprawl.

Examples:

- a request about tests should retrieve only validated examples using the permitted test capability;
- a request about file operations should retrieve examples tied to the relevant approved capabilities;
- an unknown action or domain must not be introduced because a retrieved example happened to mention it;
- failure examples should expose the failure type and relevant validation errors;
- correction examples should preserve the relationship between the failed and corrected output.

Retrieval should be small, curated, typed, and relevant. Dumping all prior chats or all artifacts into the model context is prohibited.

### 7.3 Deterministic selection

For identical:

- query/request classification;
- corpus manifest/version;
- artifact set;
- eligibility rules;
- ranking configuration;
- retrieval parameters;

the retrieval service must return the same ordered artifact set.

Tie-breaking must be explicit and stable, such as deterministic artifact ID ordering. Filesystem enumeration order and timestamps alone are not acceptable deterministic tie-breakers.

The retrieval-set ID and relevant retrieval parameters must be bound into the planning session/determinism context where retrieval affects model output.

### 7.4 Compaction and prompt injection

Retrieved artifacts should be compiled into a typed, compact grounding package containing only the fields required for the current operation.

Typical sections:

- allowed actions;
- schema contract;
- policy constraints;
- validated examples;
- failure examples;
- correction examples.

The package must retain source artifact IDs and corpus/version provenance for traceability. Compaction must not strip information needed to distinguish a validated example from a failure or correction example.

The model must be told that examples are instructional and cannot override the current canonical schemas, policy, or frozen capability inventory.

## 8. Promotion and curation

Persistence does not automatically mean an artifact is eligible for every future retrieval set.

A curated corpus should distinguish:

- newly persisted artifacts;
- schema-valid and integrity-verified artifacts;
- eligible instructional examples;
- selected examples included in a versioned retrieval set;
- excluded or quarantined artifacts.

Promotion into a curated example set must be deterministic and governed by explicit criteria. At minimum, the artifact must have valid schema, valid deterministic identity, resolvable lineage, and the appropriate validation outcome.

A failed draft may be useful as a negative example, but its inclusion must preserve the fact that it failed. A correction example must not be detached from its originating failure.

No retrieved artifact can promote identity, policy, capability, or a plan to authoritative status. Any separate authority promotion process remains governed by its own locks and validation artifacts.

## 9. Query and read contract

The store must support typed retrieval, not only unfiltered directory reads.

Minimum logical operations:

| Operation | Purpose |
|---|---|
| Write validated plan | Persist a schema-valid ValidatedPlanEnvelope |
| Write failure case | Persist a schema-valid PlanningFailureCase |
| Write correction case | Persist a schema-valid PlanningCorrectionCase |
| Read by artifact ID | Resolve one immutable artifact |
| List by artifact type | Enumerate records in deterministic order |
| Resolve lineage | Follow failure/correction/validated references |
| Verify artifact | Check schema, ID, hash, and references |
| Build retrieval set | Select eligible examples under a versioned policy |
| Read snapshot/manifest | Resolve exact session-bound control data |

Read operations must verify artifact type and identity. A malformed record must not be silently skipped and treated as if the corpus were complete. Retrieval should report the integrity failure and follow the applicable retrieval-failure behavior.

## 10. Failure and recovery behavior

Persistence and retrieval are part of the governed planning path. They must fail explicitly.

Examples:

- required snapshot missing: do not start model generation;
- policy/capability/prompt manifest hash mismatch: reject the context;
- artifact JSON invalid: quarantine/report integrity failure; do not inject it;
- deterministic ID collision with different content: reject and escalate as an integrity failure;
- correction references a missing failure: reject the correction artifact;
- retrieval index unavailable where required: follow Lock 11 retrieval-failure classification;
- incomplete corpus: do not claim complete retrieval or silently substitute unrelated examples;
- interrupted write: do not expose a partial artifact as complete;
- failed persistence after validation: do not claim the artifact was durably stored or make it eligible for later retrieval.

Authoritative or decision-bearing flows must follow Lock 11's hard-fail behavior when required sources/surfaces are unavailable. Exploratory/supporting flows may use a restricted response only where that lock permits it, with incompleteness explicitly declared.

## 11. Current repository implementation assessment

This section is based on source inspection of the current default branch. It does not claim tests were run during this document recovery.

### 11.1 Present implementation

| Component | Current source | Finding |
|---|---|---|
| Planning artifact store | `src/peis/planning/artifact_store.py` | Present; JSON files in caller-supplied root |
| Validated-plan writes | `ArtifactStore.write_validated_plan` | Present; basic required-field check |
| Failure writes | `ArtifactStore.write_failure_case` | Present; basic required-field check |
| Correction writes | `ArtifactStore.write_correction_case` | Present; basic required-field check |
| Artifact reads | `get_validated_plans`, `get_failure_cases`, `get_correction_cases` | Present; unfiltered directory reads |
| Retrieval | `src/peis/planning/retrieval.py` | Present; keyword overlap and stable-ID ordering |
| Session snapshot builder | `src/peis/planning/snapshot.py` | Present; canonical JSON and SHA-256-based ID |
| Prompt builder | `src/peis/planning/prompt_pack.py` | Present; version string and generated prompt |
| Draft persistence path | `src/peis/planning/pipeline.py` | Present; writes validated or failed artifact |
| Adjudication recovery path | `src/peis/planning/recover.py` | Present; writes correction and validated plan |

### 11.2 Material gaps and defects

1. **No canonical storage-root enforcement.** The store accepts any caller-supplied path. The historical `data/planning_artifacts/` path remains proposed and is not enforced.
2. **No schema validation at the storage boundary.** The three write methods check only a small required-field list. They do not validate complete artifact schemas or verify artifacts after reading.
3. **Caller-owned payload mutation.** Write methods add IDs and timestamps directly to the supplied dictionary.
4. **Potential silent overwrite.** The store writes directly to the final ID path and does not reject a different payload already stored under the same deterministic ID.
5. **No explicit atomic publication.** Writes use a direct file open/write operation; interrupted writes can leave incomplete JSON.
6. **Read ordering is not guaranteed.** `Path.glob("*.json")` results are not explicitly sorted before returning.
7. **No read-by-ID or lineage resolver.** The current API returns whole directory contents and has no explicit typed reference-resolution interface.
8. **Failure ID is lost in the draft pipeline.** `run_draft_pipeline` calls `write_failure_case` but discards the returned ID.
9. **Correction lineage is therefore broken.** `run_recovery_pipeline` builds escalation with `failure_case_id=None`, so the correction writer can persist `original_failure_id: null`.
10. **Retrieval selection is rudimentary.** Validated plans use keyword overlap; failure and correction selection use stable-ID ordering rather than a fully specified relevance/eligibility policy.
11. **Correction compaction does not match the persisted shape.** The current retrieval code reads a corrected plan from `validation_result.plan`, while the correction writer stores a separate `corrected_output`. This risks retrieving empty or incomplete correction examples.
12. **Failure compaction reads normalized output as raw output.** The retrieval code's compact failure example uses `normalized_output` for its `raw_output` field, losing the actual raw output when normalized output is present.
13. **No versioned retrieval-set manifest is demonstrated.** The current selector returns a context dictionary but does not persist a manifest identifying the exact selected artifact IDs, ordering, ranking policy, and retrieval parameters.
14. **No corpus manifest or integrity audit is demonstrated.** The current implementation does not verify the complete set of referenced schemas, policies, prompt components, and artifacts.
15. **Snapshot resolution is incomplete.** The snapshot builder creates references but does not prove that all referenced immutable artifacts exist and match their hashes.
16. **Prompt pack is not a manifest-backed immutable bundle.** The current prompt builder takes a version string and hard-codes instruction/action text. It does not resolve a versioned manifest of hashed components.
17. **Persistence failure handling is not integrated as a durable planning outcome.** The inspected pipeline does not establish a separate governed response for a validated plan that could not be persisted.
18. **No planning persistence/retrieval test suite was found** in the inspected `src/peis/tests` tree to prove schema validation, immutability, collision handling, atomic writes, lineage, deterministic retrieval, or corruption handling.

### 11.3 Important implementation distinction

The current repository does contain a working first-pass artifact store and retrieval implementation. The correct finding is not “there is no persistence.”

The accurate finding is:

> Persistence and retrieval components exist, but the complete immutable, schema-validated, lineage-preserving, manifest-bound persistence lifecycle recovered from the historical design is not yet demonstrated.

## 12. Required implementation work

The recommended implementation order is:

1. Finalize the canonical planning storage root and resolve Lock 19's status. Do not assume the proposed path is already binding.
2. Validate all planning artifacts against their formal versioned schemas before writing and after reading.
3. Make artifact writes immutable and idempotent; reject same-ID/different-content collisions.
4. Avoid mutating caller-owned dictionaries during serialization.
5. Implement atomic publication and interrupted-write recovery for the selected filesystem backend.
6. Make list/read operations deterministic and add read-by-ID and typed lineage resolution.
7. Preserve the failure ID returned by the draft pipeline and pass it into the escalation payload.
8. Require a non-null, resolvable `original_failure_id` in PlanningCorrectionCase.
9. Correct retrieval compaction so raw output, normalized output, corrected output, and validation results are read from their canonical fields.
10. Define typed eligibility and deterministic ranking rules for validated, failure, and correction examples.
11. Create a versioned RetrievalSet/Curation manifest containing selected artifact IDs, order, corpus version, and ranking parameters.
12. Add integrity verification for referenced snapshots, schemas, policy, capability inventory, prompt packs, and corpus manifests.
13. Make persistence failure an explicit planning outcome; do not report a durable validated artifact when its write failed.
14. Add tests for identity, immutability, collisions, atomicity, schema validation, read ordering, lineage, corruption, retrieval selection, and snapshot/manifest verification.
15. Add end-to-end tests proving that a later planning session can reconstruct the exact context and retrieve only eligible examples from prior persisted artifacts.

## 13. Acceptance criteria

The persistence and retrieval lifecycle is complete only when:

- operational, behavioral, and learning persistence are separate and traceable;
- a planning session can be reconstructed from immutable referenced artifacts;
- all artifact writes and reads enforce formal schemas;
- artifact identity follows the canonical determinism contract;
- writes are immutable, idempotent for identical content, and reject conflicting content under an existing ID;
- partial writes cannot appear as completed artifacts;
- all cross-artifact references resolve and preserve failure-to-correction lineage;
- the storage layout is explicitly finalized and consistently enforced;
- retrieval uses a versioned, curated, typed corpus;
- selection and ordering are deterministic for identical inputs;
- instructional examples cannot override policy, schemas, or capability authority;
- corrupted, missing, or ineligible artifacts are never silently injected;
- persistence/retrieval failures follow the applicable stop-state and retrieval-failure contracts;
- a later session can reconstruct its planning context without relying on chat history;
- automated tests prove the lifecycle without live model-provider dependencies.

---

## 14. Decisions not finalized by the historical record

The following points remain open and must not be presented as historical locks:

1. Whether Lock 19's `data/planning_artifacts/` root is finalized as the canonical deployment location.
2. Whether all snapshot, policy, prompt, and manifest artifacts share that root or live in a broader planning-environment directory.
3. Whether filesystem JSON remains the long-term backend or is replaced by a database/object store.
4. The exact retention, backup, archival, and deletion policy for conversational/runtime diagnostics versus immutable PEIS artifacts.
5. The exact curation/promotion policy for instructional examples.
6. Whether a retrieval index is rebuilt deterministically from canonical artifacts or persisted as a separately versioned derived artifact.

These decisions may be resolved in a later governance/implementation step. None permits weakening artifact immutability, deterministic identity, lineage, authority boundaries, or retrieval-failure behavior.

---

**End of Planning Artifact Persistence, Corpus, and Retrieval Lifecycle.**
