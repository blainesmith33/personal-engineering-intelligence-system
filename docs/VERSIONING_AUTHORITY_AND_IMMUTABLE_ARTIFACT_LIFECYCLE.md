# PEIS — Versioning Authority and Immutable Artifact Lifecycle

**Document class:** Historical decision recovery, versioning contract analysis, and implementation gap assessment  
**Version:** 1.0  
**Status:** Deterministic artifact identity and version-bound promotion requirements recovered; system-wide versioning authority model unresolved  
**Scope:** Object versions, schema versions, subsystem and pipeline versions, model/configuration versions, central version authority, immutable artifact identity, canonical version selection, supersession, correction, and promotion binding  
**Related documents:**
- `docs/FORMAL_GOVERNANCE_LOCK_REGISTER.md`
- `docs/UNIVERSAL_DESIGN_DOCUMENT_v1.1.md`
- `docs/DETERMINISTIC_EXECUTION_AND_VALIDATION_CONTRACT.md`
- `docs/PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md`
- `docs/PLANNING_ARTIFACT_PERSISTENCE_AND_RETRIEVAL_LIFECYCLE.md`
- `docs/WRITER_ARTIFACT_LIFECYCLE_AND_PERSISTENCE_POLICY.md`
- `docs/RELATIONSHIP_PERSISTENCE_AND_LIFECYCLE_POLICY.md`
**Primary historical sources:**
- `extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md`
- `extracted_chats/PEIS Planning Review_69ce7d11-082c-83e8-9523-b2bf00c68cb2.md`
- `extracted_chats/PEIS - IMP_69c96f01-a78c-83e8-9f09-58676374c3e6.md`

---

## 1. Purpose and recovery status

The historical Project Index explicitly identifies versioning at multiple levels and asks what the source of truth for version identity should be: object-carried version context, a central version registry, or a hybrid.

The recovered record does not show a final selection among those alternatives. It also asks whether versioning is per object, schema, subsystem, or full system.

This document therefore distinguishes:

- **Recovered binding requirements:** immutable/version-bound promotion, determinism-envelope version capture, and new artifact identity when output-affecting inputs change.
- **Existing repository behavior:** specific version fields and content-derived identifiers in planning artifacts, schemas, and registries.
- **Unresolved architecture:** the authoritative source of version identity across PEIS and canonical-version selection.
- **Recommendations:** a proposed way to reconcile these requirements without presenting it as a historical lock.

No new numbered governance lock is created here.

## 2. Historical versioning requirements recovered

### 2.1 Structural change requires a new version

The Project Index's Versioning Scope section records the principle:

> any structural change → new version

The historical text asks whether versioning applies per object, schema, subsystem, or full system. The general principle is recovered; the exact scope and version-authority implementation are not fully locked in the available source.

A structural or behavior-affecting change must not be silently represented as the same immutable version. At minimum, the change must produce a new version identity at the layer whose contract changed and a new evaluation/artifact identity wherever the changed input affects artifact creation.

### 2.2 Version identity is part of reproducibility

Lock 14 defines a determinism envelope covering:
- content hash and upstream source object IDs;
- exact source object versions;
- schema version;
- policy snapshot;
- primary and ordered supplemental evidence snapshots;
- extractor binary and configuration hashes;
- processing-pipeline version;
- model hash where used;
- embedding-model version;
- advisory retrieval-set ID where retrieval is used.

It states that an artifact is deterministic only when all inputs influencing its creation are explicitly captured and identical. Any changed input requires a new artifact.

Artifact identity derives from the normalized determinism envelope, artifact-specific content, and schema version. Timestamps, random values, and runtime-dependent ordering are excluded.

### 2.3 Promotion is bound to an exact source version

Lock 8 establishes the strict identity authority boundary: GA0 may only be created through explicit promotion.

Lock 9 requires a persisted VALIDATED transition artifact. It includes:
- source object ID;
- source authority class (GA6 or GA7);
- target authority class;
- validation checks and results;
- evidence and policy bindings;
- validator identity;
- conflict-check result;
- source object version;
- schema version;
- result status.

The source version is mandatory. Validation applies to a specific version, not merely to an object identity. Promotion may proceed only when the validated artifact's source version and target class match the object being promoted.

A changed source version cannot reuse validation performed against an earlier version.

### 2.4 Version changes do not silently rewrite history

The governance register records that halted artifacts are never mutated or reused as a new evaluation context. Recovery creates a new evaluation context, determinism envelope, and artifact IDs.

The planning artifact contracts similarly require immutable snapshots and content-derived identities. Prompt-pack changes create a new version and identity. Session snapshots bind exact versions of schemas, prompts, corpora, and model identity.

These are concrete manifestations of the broader immutability and version-binding doctrine.

## 3. Version dimensions must remain distinct

PEIS has multiple version dimensions. They must not be collapsed into one global version string.

| Version dimension | What it identifies | Existing evidence |
|---|---|---|
| Object/artifact version | A particular immutable object state or revision | Source object version in VALIDATED artifact; content-derived artifact IDs |
| Schema version | The structure and validation contract for an artifact type | Schema-version fields in planning schemas and records |
| Policy version/snapshot | The governance rules applied to an evaluation | Immutable policy snapshot IDs |
| Evidence snapshot version/identity | Exact evidence used | Lock 10 evidence snapshot IDs |
| Pipeline version | Processing implementation and behavior | Lock 14 processing-pipeline version |
| Extractor binary/configuration | Exact extraction implementation and configuration | Lock 14 hashes |
| Prompt-pack version | Exact prompt/role contract components | PromptPackManifest design and session binding |
| Model version/identity | Exact provider/model/revision/hash | PlanningSessionSnapshot and determinism contracts |
| Embedding-model version | Vector representation model | Lock 14 and retrieval context |
| Retrieval-set version/identity | Exact selected retrieval corpus/set | Lock 14 advisory retrieval-set ID and curated retrieval design |
| Capability registry/snapshot version | Exact executable capability surface | CapabilityInventorySnapshot and registry version fields |
| Subsystem release/version | A coherent subsystem implementation release | No complete central release-version authority found |
| System release/version | A compatible PEIS-wide release composition | No complete system-wide version authority found |

Each dimension has its own identity semantics and compatibility rules. A schema version is not an object version. A model hash is not a pipeline version. A system release label cannot replace the exact immutable component references used by an artifact.

## 4. Deterministic artifact identity versus human-readable version labels

These are separate concepts.

### 4.1 Artifact identity

An artifact ID identifies exact canonical content and the determinism context that produced it. Under the applicable artifact contract, it is derived from canonicalized payload, schema version, and all required output-affecting inputs.

If any identity-bearing input changes, the artifact ID changes.

### 4.2 Version label

A version label such as `1.0`, `v1.1`, or a monotonically assigned revision is useful for humans, compatibility declarations, and ordered history. A label alone does not prove content identity or reproducibility.

### 4.3 Canonical version

A canonical version is the version currently designated as the valid/current reference for a particular governed purpose. It must be selected by an explicit authority and lifecycle rule, not inferred from:
- the highest semantic version string;
- the latest timestamp;
- the lexicographically greatest ID;
- whichever version was most recently retrieved;
- whichever version a model recommends.

The repository's historical material does not yet define one complete canonical-version selection protocol for all object types.

## 5. The unresolved version-authority architecture

The Project Index explicitly asks which mechanism is the source of truth for version identity:

1. Object carries full version context.
2. Central version registry.
3. Hybrid.

No final answer is recorded in the recovered passages.

### 5.1 Object-carried version context

Advantages:
- the artifact is self-describing;
- exact source/schema/policy bindings travel with the object;
- an artifact can be independently verified without guessing its environment.

Risks:
- duplicate or inconsistent version metadata across objects;
- no authoritative global sequence or canonical pointer;
- difficult cross-object discovery and supersession tracking.

### 5.2 Central version registry

Advantages:
- central discovery of version history and canonical references;
- one place to validate lineage and version relationships;
- easier enumeration of superseded, active, or quarantined versions.

Risks:
- central registry becomes a critical governance dependency;
- registry state can be mutated or become inconsistent unless strongly governed;
- an artifact may become unverifiable if it depends on a registry lookup that is unavailable;
- a mutable pointer must not rewrite the immutable historical record.

### 5.3 Hybrid model

A hybrid could preserve immutable version and provenance context inside each artifact while using a central registry for discovery, lineage, and explicitly authorized canonical-reference changes.

This appears compatible with PEIS's existing immutable artifact and snapshot-binding direction, but **it is a recommendation, not a recovered decision**. The user must approve the architecture before it is treated as binding.

## 6. Recommended separation of responsibilities

Subject to explicit approval, a coherent model would separate:

1. **Artifact identity:** content/determinism-derived ID stored with the immutable artifact.
2. **Declared version:** schema-defined version/revision fields carried by the artifact where appropriate.
3. **Version lineage:** explicit references to predecessor, correction, or supersession artifacts.
4. **Version registry:** an index of immutable artifacts and authorized lifecycle relationships.
5. **Canonical designation:** a separately governed pointer or decision identifying which version is canonical for a specific purpose.
6. **Compatibility policy:** rules governing whether versions of schemas, policies, prompts, models, and subsystems may be used together.

The registry must not rewrite artifact content or create authority. A registry pointer is a reference decision, not an authority promotion.

## 7. Immutability and change handling

The following are recommended invariants consistent with recovered locks and current artifact contracts. They should be ratified in a dedicated versioning lock before implementation.

### 7.1 Immutable artifact content

Once an artifact is committed:
- identity-bearing content must not be edited in place;
- its ID must continue to resolve to the same canonical content;
- a correction creates a new artifact with explicit lineage;
- a schema migration creates a new artifact/version where the representation or semantics change;
- historical content remains distinguishable from the current canonical reference.

### 7.2 New version versus new artifact

A single logical object may have multiple immutable artifact versions. Each version must have a distinct identity whenever its canonical content or determinism context changes.

A new evaluation under changed inputs produces a new evaluation artifact even if the human-readable object version is unchanged by a domain-specific rule. Conversely, a schema change may require a new schema version and new artifact identity even if the business meaning appears unchanged.

The exact mapping between logical object identity, object revision, schema version, and deterministic artifact ID must be specified per artifact family.

### 7.3 Corrections

A correction must:
- identify the exact artifact being corrected;
- preserve the original artifact;
- record the correction reason and supporting evidence;
- create a new artifact identity;
- retain lineage to the prior version;
- undergo the applicable validation and authority process.

A correction does not automatically become canonical or authoritative.

### 7.4 Supersession

Supersession must be an explicit governed relationship between versions. It must not be inferred solely from timestamps, version-number ordering, or the existence of a later artifact.

The prior artifact remains historically resolvable. A superseded artifact must not be silently substituted as current, nor silently deleted if it is needed for audit, evidence, or promotion lineage.

### 7.5 Conflicting versions

If two versions make incompatible claims or both purport to be canonical:
- preserve both immutable artifacts;
- record the conflict and relevant evidence;
- apply the applicable conflict-resolution and authority contracts;
- do not automatically choose the newest or highest-numbered version;
- require user arbitration where Lock 18 applies;
- represent the resolution as a new decision/evaluation context rather than mutating either source.

## 8. Version binding across validation and promotion

A VALIDATED transition artifact must bind to the exact source version it validates.

The promotion engine must reject:
- a source artifact whose current content does not match its claimed identity;
- a source version different from the one recorded in the VALIDATED artifact;
- a changed schema or policy context not represented in the validation;
- missing or mismatched evidence bindings;
- a target authority class different from the validated target;
- a validation artifact that is not VALID.

A new source version requires a new validation evaluation. An earlier VALIDATED artifact cannot be replayed against a changed source version.

This is a recovered binding requirement, not merely a recommendation.

## 9. Compatibility and version changes

Versioning must support compatibility decisions across related components.

Recommended requirements:
- every versioned component declares its component type and version;
- compatibility is checked explicitly rather than inferred from version-string similarity;
- breaking schema changes require a new schema version;
- prompt, model, embedding, extractor, pipeline, policy, and capability changes are bound where they affect evaluation;
- incompatible component combinations fail closed;
- migrations preserve source identity, target identity, transformation version, and validation result;
- migration output is a new immutable artifact, not an in-place rewrite;
- version resolution is deterministic and reproducible.

The exact semantic-versioning convention, compatibility matrix, and migration protocol are not finalized in the recovered source.

## 10. Current repository implementation assessment

This assessment is based on inspection of the current default-branch repository tree and the listed source/documentation. It is not a claim that tests were executed.

### 10.1 Present foundations

| Component | Repository evidence | Finding |
|---|---|---|
| Determinism envelope | `docs/FORMAL_GOVERNANCE_LOCK_REGISTER.md`, Lock 14/16 material | Exact source versions and output-affecting inputs are required |
| Version-bound promotion | Lock 9 in governance register | VALIDATED artifact binds exact source object version |
| Planning schemas | `docs/PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md` | Schema and model version fields are documented |
| PlanningSessionSnapshot | `src/peis/planning/snapshot.py` and schema | Immutable session context with content-derived ID is present |
| Prompt-pack version binding | Planning schema/lifecycle documents | Design binds exact prompt-pack version; complete manifest implementation is incomplete |
| Capability registry | `src/peis/execution/registry.py` | In-memory capability allow-list; no central artifact-version registry |
| Planning artifact IDs | `src/peis/planning/artifact_store.py` | IDs are derived from canonical JSON hashes for planning artifact writes |
| Execution result identity | `src/peis/execution/` and execution contract | Content-derived identity model exists; integrity gaps are documented |

### 10.2 Missing or incomplete implementation

The inspected repository does not demonstrate:
- a PEIS-wide central version registry;
- an authoritative canonical-version selection service;
- a universal logical-object identity-to-version mapping;
- a universal immutable artifact revision/lineage protocol;
- a generic versioned-object repository;
- explicit version supersession and correction records for all artifact families;
- a compatibility matrix for schemas, policies, prompts, models, pipelines, and subsystems;
- a complete migration protocol with source/target identity and validation;
- a single approved versioning authority model (object-carried, central, or hybrid).

### 10.3 Existing code caveats

The current planning `ArtifactStore` computes SHA-256 over canonical JSON for plan/failure/correction payloads. It then mutates the caller-provided dictionary to add the ID and timestamp, writes directly to the final file, and does not implement collision verification, schema validation, or a central version registry.

The execution `CapabilityRegistry` is a runtime allow-list of executable capabilities. It is not a central registry of artifact versions or canonical object history.

The presence of schema-version fields, snapshot IDs, or content-derived artifact IDs does not establish that PEIS has solved global version authority.

### 10.4 Accurate status

PEIS has important version-binding and deterministic identity foundations, especially in Locks 14, 16, and 9. Several artifact families carry explicit version context. However, the global source of truth for version identity, canonical-version selection, cross-subsystem compatibility, and generic supersession/lineage management remain unresolved or unimplemented in the inspected repository.

## 11. Recommended implementation sequence

1. Recover any additional historical decision text on version authority, if available.
2. Explicitly choose object-carried, central registry, or hybrid authority.
3. Define logical object identity separately from immutable artifact identity.
4. Define version dimensions and ownership for each artifact family.
5. Define the canonical version designation and who/what may change it.
6. Define immutable version lineage, correction, supersession, conflict, and archival semantics.
7. Define schema/policy/model/prompt/pipeline compatibility rules.
8. Define the exact mapping from version context to Lock 14/16 determinism-envelope fields.
9. Ensure VALIDATED and promotion records bind to exact immutable source versions.
10. Implement the version registry or equivalent only after the authority decision is approved.
11. Add tests for immutable content, changed-input identity, version collision, source-version mismatch, supersession, canonical-pointer authorization, migration, and deterministic compatibility resolution.

## 12. Decision register

| Requirement / decision | Recovered status |
|---|---|
| Structural change requires a new version | Recorded historical principle |
| Changed determinism input requires a new artifact identity | Locked by Lock 14 / Lock 16 |
| Exact source versions included in determinism context | Locked |
| Promotion validation binds to exact source version | Locked by Lock 9 |
| Artifact IDs derive from canonical content and determinism inputs | Locked for covered artifact classes |
| Timestamps excluded from identity hashing | Locked |
| Versioning applies per object/schema/subsystem/system | Scope question raised; complete mapping unresolved |
| Object-carried vs central vs hybrid version authority | Open |
| Central version registry | Not implemented in inspected tree |
| Canonical-version selection authority | Not fully specified |
| Universal correction/supersession protocol | Not finalized across artifact families |
| Semantic-versioning convention | Open |
| Cross-component compatibility matrix | Not finalized |
| Migration and archival protocol | Not finalized |

The version-authority choice and canonical-version rules require explicit user approval and should be recorded as a new governance lock. This document does not choose an option on the user's behalf.

---

**End of Versioning Authority and Immutable Artifact Lifecycle.**
