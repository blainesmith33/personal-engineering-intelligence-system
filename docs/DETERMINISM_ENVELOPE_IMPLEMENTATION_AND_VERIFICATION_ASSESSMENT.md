# PEIS — Determinism Envelope Implementation and Verification Assessment

**Document class:** Historical lock reconciliation, implementation audit, and verification gap assessment  
**Version:** 1.0  
**Status:** Locks 14 and 16 recovered as binding and distinct; current core envelope is partial; planning/runtime integration is incomplete; end-to-end reproducibility is not demonstrated  
**Scope:** Determinism inputs, source fingerprints and versions, schema/policy/evidence binding, processing identity, model/runtime configuration, capability snapshots, prompt packs, retrieval identity, canonicalization, artifact hashing, persistence integrity, replay, and verification tests  
**Related documents:**
- `docs/FORMAL_GOVERNANCE_LOCK_REGISTER.md`
- `docs/DETERMINISTIC_EXECUTION_AND_VALIDATION_CONTRACT.md`
- `docs/PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md`
- `docs/PLANNING_ARTIFACT_PERSISTENCE_AND_RETRIEVAL_LIFECYCLE.md`
- `docs/CAPABILITY_INVENTORY_AND_SESSION_SNAPSHOT_GOVERNANCE.md`
- `docs/PROMPT_PACK_GROUNDING_CORPUS_AND_CURATED_LEARNING_LIFECYCLE.md`
- `docs/VERSIONING_AUTHORITY_AND_IMMUTABLE_ARTIFACT_LIFECYCLE.md`
**Primary historical sources:**
- `extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md`
- `extracted_chats/PEIS Planning Review_69ce7d11-082c-83e8-9523-b2bf00c68cb2.md`
- `extracted_chats/PEIS - IMP_69c96f01-a78c-83e8-8dc6-56418406f6f4.md`

---

## 1. Executive finding

The historical corpus contains two separately finalized and binding determinism locks:

- **Lock 14** defines the global envelope for evidence-bound, decision-bearing, promotable, identity-affecting, or reproducibility-critical artifacts.
- **Lock 16** defines concrete PEIS planning/runtime fields for artifacts, planning, validation, execution, retrieval binding, and promotion.

They overlap but are not textually identical. The Formal Governance Lock Register explicitly says to preserve both and not silently merge them. A future canonical composition/mapping must be approved.

The current repository contains a core `DeterminismEnvelope` dataclass and some deterministic-ID helpers, but the core dataclass covers only a subset of Lock 14 and does not implement Lock 16. Planning uses a separate dictionary-shaped envelope expectation. The planning snapshot, prompt builder, retrieval layer, and artifact store do not together demonstrate that every output-affecting input is captured, verified, hashed, and replayable.

**Accurate conclusion:** PEIS has determinism foundations and partial local enforcement. It does not yet demonstrate implementation of the complete binding contracts in Locks 14 and 16, nor end-to-end cross-run reproducibility.

This document is an assessment and recovery artifact. It does not alter either lock or invent the missing envelope composition.

## 2. Recovered Lock 14 — global determinism contract

Lock 14 applies to artifacts that are evidence-bound, decision-bearing, promotable, identity-affecting, or reproducibility-critical.

Its envelope captures four groups:

| Group | Required content |
|---|---|
| `input_fingerprint` | Content hash, source object IDs, exact source object versions |
| `environment` | Schema version, policy snapshot ID, evidence binding |
| `processing` | Extractor binary hash, extractor configuration hash, processing-pipeline version |
| `model_context` | Model hash when used, embedding-model version, advisory retrieval-set ID when used |

Binding rules:
- All inputs that influence artifact creation must be explicitly captured.
- Any changed input requires a new artifact.
- Identity derives from normalized envelope, artifact-specific content, and schema version.
- Timestamps, random values, and runtime-dependent ordering are excluded.
- Lists are deterministically ordered, duplicates removed, null/empty fields normalized, and evidence binding normalized under Lock 10.
- Optional model/retrieval fields may be omitted only when inapplicable under the schema; applicable values must be bound.
- Missing or violated envelopes cause structural failure and `HALT_STRUCTURAL`.
- In-place artifact mutation and hidden environmental dependencies are prohibited.

The source of truth is the original Project Index's finalized Lock 14 section, not a later shorthand summary.

## 3. Recovered Lock 16 — planning/runtime determinism contract

Lock 16 applies to all PEIS artifacts, planning, validation, execution, retrieval binding, and promotion.

Its concrete envelope contains:

| Field | Requirement |
|---|---|
| `schema_version` | Required |
| `evidence_binding` | Required; one primary snapshot and ordered supplemental snapshot IDs |
| `policy_snapshot_id` | Required |
| `capability_inventory_snapshot_id` | Required |
| `prompt_pack_version` | Required |
| `model_identity` | Required; model name, model hash, provider |
| `execution_config` | Required when model execution occurs; actual precision, batch size, device, gradient-checkpointing state |
| `retrieval_context` | Required when retrieval influences output; retrieval-set ID, embedding-model version, top-k |

Additional binding rules:
- Model hash must uniquely identify weights, quantization, and runtime configuration sufficiently to distinguish materially different model execution environments.
- Execution configuration records actual runtime settings, not intended settings.
- Retrieval identity and parameters are mandatory when retrieval influences output.
- All fields must be present or explicitly null where permitted.
- Evidence binding is normalized under Lock 10.
- Keys are sorted; implicit defaults are prohibited.
- Artifact identity derives from the envelope and payload.
- Timestamps, logging metadata, and runtime-only diagnostics are excluded.
- Missing required fields, incomplete evidence, missing capability/prompt binding, incomplete model identity, unbound retrieval, or unknown execution configuration cause failure.

Identical envelope fields and identical payload inputs represent the same evaluation. Any changed field requires a new evaluation and artifact identity.

## 4. Lock 14 and Lock 16 must not be silently collapsed

The two locks serve related but distinct scopes.

Lock 14 contributes global source/content fingerprinting, source object versions, extractor identity, and processing-pipeline identity.

Lock 16 contributes the concrete planning/runtime environment: capability snapshot, prompt pack, model provider/name/hash, actual execution configuration, and retrieval parameters.

The current governance register preserves this distinction. The existing technical contract also explicitly says a canonical envelope composition/mapping must be approved and documented.

A valid reconciliation must answer:
1. Is Lock 16 a planning/runtime specialization of Lock 14?
2. Which Lock 14 fields are inherited into planning/runtime evaluations?
3. Which Lock 16 fields apply to non-planning artifact classes?
4. How are shared concepts represented once without losing either lock's semantics?
5. How are fields explicitly marked not applicable versus missing?
6. What version identifies the reconciled envelope schema?
7. Which artifact classes require the global, planning/runtime, or combined envelope?

Until those decisions are approved, implementations must not silently omit fields or claim that one partial structure satisfies both locks.

## 5. Actual repository implementation audit

The following findings are based on inspection of the current default-branch tree and source files. This document does not claim that tests were executed.

### 5.1 Core DeterminismEnvelope

File: `src/peis/core/determinism.py`

The frozen dataclass currently contains:
- `file_hash`
- `extractor_binary_hash`
- `extractor_config_hash`
- `schema_version`
- `evidence_snapshot_id`
- `policy_snapshot_id`
- optional `model_hash`
- optional `advisory_retrieval_set_id`

It validates non-empty required strings, supports serialization/deserialization, exact equality/diff, same-envelope assertions, and a `requires_new_artifact` comparison.

**What is present:** useful immutable value-object behavior and a basic changed-envelope check.

**What is missing relative to Lock 14:** explicit source object IDs and versions, structured input fingerprint, nested environment/processing/model context, evidence-binding shape with primary plus ordered supplemental snapshots, explicit embedding-model version, and a pipeline-version field.

**What is missing relative to Lock 16:** capability inventory snapshot ID, prompt-pack version, model name/provider, actual execution configuration, structured retrieval-set/embedding/top-k context, and explicit required-versus-not-applicable field semantics.

The current class therefore cannot represent either complete locked envelope by itself.

### 5.2 Planning session snapshot

File: `src/peis/planning/snapshot.py`

The builder creates a snapshot containing:
- capability inventory snapshot ID;
- policy snapshot ID;
- plan and action schema versions;
- prompt-pack version;
- grounding corpus version;
- curated-example and correction-case set IDs;
- model provider, model ID, optional revision/hash;
- session ID and startup-state hash.

It derives a deterministic ID from sorted compact JSON and excludes ID/timestamp from the hashed body.

**Gaps:**
- the helper is named `_blake3_like_hash` but actually uses SHA-256, a misleading name;
- the builder does not validate that referenced snapshots/manifests exist or match declared hashes;
- the snapshot is not itself the Lock 16 determinism envelope;
- the current schema/builder and runtime expectation have documented inconsistencies;
- no end-to-end verification shows that the snapshot's referenced component identities are resolved and frozen before generation.

The snapshot is a useful planning-environment record, not proof that all output-affecting inputs are bound.

### 5.3 Prompt-pack construction

File: `src/peis/planning/prompt_pack.py`

The current builder accepts a prompt version string and assembles a prompt from:
- a system header containing that version string;
- objective text;
- grounding examples;
- static instructions.

**Gaps:**
- no PromptPackManifest is loaded or verified here;
- no immutable component-file hashes are checked;
- no rendered-prompt hash or prompt-input identity is produced;
- grounding serialization uses Python string formatting of nested values rather than a defined canonical serialization contract;
- no explicit guarantee exists that equivalent grounding inputs produce byte-identical prompt output across supported runtime versions;
- no integration here verifies that the prompt version corresponds to the exact component bytes used.

The version string alone does not prove prompt identity.

### 5.4 Retrieval and grounding

File: `src/peis/planning/retrieval.py`

The current retrieval layer loads validated plans, failures, and corrections. It uses keyword-overlap scoring for validated plans and ID-based ordering for failure/correction examples.

**Gaps:**
- no retrieval-set ID is produced;
- no embedding model or version is involved or bound;
- no top-k/selection-parameter record is emitted;
- no corpus snapshot or source-version manifest is attached to the selected set;
- failure selection is described as “most recent” but is ordered by stable ID, not timestamp;
- correction selection uses ID ordering;
- no prompt/retrieval replay artifact records the exact selected examples and their order.

The current behavior has some deterministic sorting, but it does not satisfy the full Lock 16 retrieval-context contract or the broader curated retrieval lifecycle.

### 5.5 Planning artifact store

File: `src/peis/planning/artifact_store.py`

The store:
- canonicalizes JSON with sorted keys and compact separators;
- hashes payloads using SHA-256;
- uses the hash to create IDs for validated plans, failure cases, and correction cases;
- adds timestamps after computing the hash.

**Gaps:**
- hashes the supplied payload but does not itself verify that the complete required determinism envelope is present or semantically valid;
- does not verify consistency between nested envelope values and top-level evidence/policy/session bindings;
- mutates the caller's dictionary by adding ID and timestamp;
- writes directly to the final file;
- does not reject a same-ID/different-content collision;
- does not recompute and verify IDs on read;
- does not enforce immutable no-overwrite behavior;
- does not visibly validate artifacts against formal JSON Schemas;
- does not establish that all identity-affecting values used during generation are represented in the payload.

Canonical JSON key sorting alone is not sufficient to meet the locks.

### 5.6 Existing tests

File: `src/peis/tests/test_core_determinism.py`

The inspected tests establish:
- an envelope compared with itself does not require a new artifact;
- changing the file hash requires a new artifact.

They do not test:
- every field independently;
- source object ID/version changes;
- evidence supplemental ordering and normalization;
- Lock 16 fields;
- required versus explicitly-null conditional fields;
- envelope/payload consistency;
- canonical hash identity;
- timestamp/logging exclusion;
- deterministic list ordering and duplicate handling;
- same-ID/different-content collision;
- immutable persistence and read-time hash verification;
- snapshot component resolution;
- prompt-pack content identity;
- retrieval-set identity and stable selection;
- end-to-end replay across runs.

The presence of two unit tests is not evidence of full reproducibility.

## 6. Cross-component consistency requirements

A compliant implementation must validate agreement between the determinism envelope and the artifact that carries it.

At minimum:
- envelope schema version must match the artifact's declared schema contract;
- source object IDs and versions must resolve to the exact immutable sources used;
- content fingerprint must match the canonical input bytes/content under the declared normalization;
- evidence binding must match the artifact's evidence binding exactly;
- policy snapshot ID must resolve and match the policy actually applied;
- capability snapshot ID must resolve to the exact allowed-action surface used;
- prompt-pack version must resolve to immutable prompt components and the exact rendered prompt input;
- model identity must describe the actual model weights/provider/revision and relevant quantization/runtime;
- execution configuration must record actual settings;
- retrieval context must identify the exact retrieval set, embedding model/version, and selection parameters when retrieval affects output;
- processing binary/configuration/pipeline versions must match the actual processor;
- all references must resolve to immutable records;
- every output-affecting input must be represented; hidden defaults and implicit environment state are forbidden.

A session snapshot and determinism envelope are related but distinct. The snapshot captures the fixed planning environment; the envelope captures all output-affecting inputs for the particular evaluation.

## 7. Canonicalization and hashing requirements

The locks require canonical identity generation. The implementation contract should explicitly specify and test:

1. Canonical serialization format and encoding.
2. Object-key ordering.
3. Numeric representation and rejection/handling of non-finite numbers.
4. Unicode normalization policy, if any.
5. Ordered-list versus set semantics for each array.
6. Duplicate elimination only where the field's contract declares set semantics.
7. Evidence-binding normalization under Lock 10, preserving ordered supplemental snapshots.
8. Required representation of not-applicable optional fields.
9. Exclusion of timestamps, logging metadata, and runtime-only diagnostics.
10. Inclusion of every output-affecting payload and determinism field.
11. Hash algorithm and digest length/version.
12. Artifact-type namespace and schema-version inclusion.
13. Recalculation and verification of IDs on read.
14. Collision behavior: same ID/same canonical bytes is idempotent; same ID/different canonical bytes is a hard integrity failure.
15. Atomic publication so partial writes cannot be mistaken for committed artifacts.

Do not sort an array whose order is semantically meaningful. Lock 10 explicitly preserves the order of supplemental evidence snapshots. The canonicalizer must follow each field's semantics rather than blindly sorting every list.

## 8. Reproducibility verification contract

A genuine reproducibility test must reconstruct an evaluation from its immutable bound inputs, not merely compare two in-memory envelope objects.

Recommended test sequence:

1. Load the exact source objects and versions named by the envelope.
2. Resolve and verify evidence, policy, capability, prompt-pack, schema, model, execution, retrieval, and processing references.
3. Reconstruct the canonical input and rendered prompt/grounding package.
4. Re-run the deterministic stages under the recorded execution context where deterministic replay is technically supported.
5. Recompute the canonical envelope and payload identity.
6. Compare the resulting artifact ID and canonical payload with the persisted original.
7. Demonstrate that changing each output-affecting input produces a new evaluation/artifact identity.
8. Demonstrate that missing, changed, or unresolvable required inputs fail closed.
9. Record any non-deterministic external/model behavior as a limitation; do not claim bit-for-bit model-output reproducibility unless it is actually guaranteed by the model/runtime stack.

The locks define identity determinism: same captured inputs and payload produce the same artifact identity. They do not, by themselves, prove that every probabilistic model invocation will emit byte-identical content. The model/runtime must be sufficiently identified and configured, and the actual replay guarantee must be stated accurately.

## 9. Recommended implementation sequence

Do not patch the current dataclass by guessing a merged schema. Resolve the lock composition first.

1. Approve the explicit relationship between Lock 14 and Lock 16: specialization, composition, or another documented mapping.
2. Define versioned envelope schemas for global and planning/runtime contexts, including applicability rules.
3. Implement typed models/builders for both contracts, with an explicit conversion/composition layer where required.
4. Resolve and verify every immutable snapshot/manifest reference before model execution.
5. Bind actual model identity and execution configuration, not intended settings.
6. Implement immutable PromptPackManifest resolution and rendered prompt identity.
7. Implement deterministic retrieval-set construction, identity, selection, and ordering.
8. Harden canonical serialization and artifact ID derivation.
9. Harden persistence with immutable writes, atomic publication, collision rejection, and read-time ID verification.
10. Ensure validation and promotion bind to the exact envelope and source version.
11. Add field-by-field, cross-component, failure-path, and end-to-end replay tests.
12. Update the lock register and technical contract only after the composition is explicitly approved.

## 10. Decision and implementation status register

| Requirement | Historical status | Inspected implementation status |
|---|---|---|
| Lock 14 global envelope | Finalized and binding | Partial core representation |
| Lock 16 planning/runtime envelope | Finalized and binding | No complete typed implementation demonstrated |
| Lock 14/16 relationship | Both binding; preserve distinction | Canonical mapping unresolved |
| Source object IDs and versions | Lock 14 required | Missing from core dataclass |
| Content/input fingerprint | Lock 14 required | One `file_hash` field only |
| Schema and policy binding | Required | Partial fields present |
| Evidence primary + ordered supplemental snapshots | Lock 10/14/16 required | Core uses one evidence snapshot ID |
| Extractor binary/configuration | Lock 14 required | Present in core dataclass |
| Processing pipeline version | Lock 14 required | Missing from core dataclass |
| Model hash | Conditional/global; required within Lock 16 model identity | Optional hash only; model name/provider absent |
| Embedding model version | Conditional when applicable | Missing from core dataclass |
| Advisory retrieval-set identity | Conditional under Lock 14 | Optional string only |
| Capability inventory snapshot | Lock 16 required | Present in planning session snapshot, not core envelope |
| Prompt-pack version | Lock 16 required | Present in session snapshot; prompt manifest verification incomplete |
| Actual execution configuration | Lock 16 conditional on model execution | Not in core envelope |
| Retrieval set, embedding version, top-k | Lock 16 conditional on retrieval | Not represented as structured context |
| Canonicalization | Both locks require it | Sorted JSON in some helpers; full rules not implemented |
| Artifact hash identity | Both locks require it | Present in planning store, with integrity gaps |
| Immutable/atomic persistence | Required by lifecycle contracts | Not demonstrated by planning store |
| Read-time identity verification | Required for integrity | Not demonstrated |
| End-to-end replay | Required by reproducibility objective | Not demonstrated by inspected tests |

## 11. Final assessment

The historical architecture is more complete than the current implementation.

The two determinism locks are finalized and binding. They must not be weakened to match the partial code. The current implementation should be brought into conformance with the locks, after the Lock 14/16 composition is formally resolved.

The most important finding is not that PEIS has no determinism code. It does. The finding is that the current code captures only a subset of the declared determinism context and does not prove that the actual inputs, prompt, retrieval selection, execution configuration, and persisted artifact identity all agree.

**PEIS currently has deterministic building blocks, not a verified end-to-end determinism guarantee.**

No tests were run as part of this document recovery and source inspection. All implementation findings above are static inspection findings.

---

**End of Determinism Envelope Implementation and Verification Assessment.**
