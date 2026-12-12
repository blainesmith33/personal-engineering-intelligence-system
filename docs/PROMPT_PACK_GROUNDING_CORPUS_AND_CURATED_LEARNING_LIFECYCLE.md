# PEIS — Prompt Pack, Grounding Corpus, and Curated Learning Lifecycle

**Document class:** Recovered behavioral-control and learning-substrate specification  
**Version:** 1.0  
**Status:** Historical design requirements recovered; immutable prompt/corpus manifests and governed curation implementation remain incomplete  
**Scope:** Prompt-pack versioning, role/output contracts, grounding precedence, corpus partitioning, retrieval-set identity, example eligibility, and learning without authority leakage  
**Related documents:**
- `docs/PLANNING_CONTROL_PLANE_ARCHITECTURE.md`
- `docs/PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md`
- `docs/PLANNING_ARTIFACT_PERSISTENCE_AND_RETRIEVAL_LIFECYCLE.md`
- `docs/CAPABILITY_INVENTORY_AND_SESSION_SNAPSHOT_GOVERNANCE.md`
- `docs/DETERMINISTIC_EXECUTION_AND_VALIDATION_CONTRACT.md`
**Primary historical sources:**
- `extracted_chats/PEIS Environment Design_69c9e242-3c84-83e8-892b-6d71f5fdb7b9.md`
- `extracted_chats/PEIS Planning Review_69ce7d11-082c-83e8-9523-b2bf00c68cb2.md`
- `extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md`

---

## 1. Purpose

This document specifies how PEIS preserves and supplies the behavioral instructions and prior examples used by the planning model.

The target is not a prompt string assembled ad hoc at runtime, nor a broad dump of conversation history. It is a versioned, reproducible grounding environment composed of:

1. authoritative machine-readable contracts;
2. a versioned prompt pack;
3. a versioned grounding corpus;
4. a deterministic, typed retrieval selection;
5. a curated instructional example set;
6. a session snapshot binding the exact versions used.

The core rule is:

> Schemas and the frozen allowed-action surface govern. The prompt pack instructs within those boundaries. Retrieved material supplies examples and context only.

This preserves the original division of responsibility: the local model retrieves and drafts; ChatGPT reasons and adjudicates when required; PEIS validates, governs, persists, and executes; the user retains final authority.

## 2. Historical decisions recovered

The PEIS Environment Design conversation establishes the following decisions.

### 2.1 Grounding precedence

The three grounding mechanisms have a strict precedence order:

1. **Schema-constrained generation and allowed-action surface.**
2. **Strict system prompt / role contract.**
3. **Retrieval context from PEIS artifacts and documentation.**

Reason recorded in the historical design: schema and allowed actions dominate prompt wording, and prompt wording dominates retrieved prose.

This is an authority order, not merely a preferred prompt layout. Lower layers cannot override higher layers.

### 2.2 Prompt pack

The prompt pack must be versioned, not assembled from untracked ad hoc instructions.

The historical suggested component layout is:

```text
prompt_pack_v1/
├── system_role.txt
├── capability_usage_rules.txt
├── domain_invention_prohibition.txt
├── output_contract.txt
├── ambiguity_policy.txt
└── examples_manifest.json
```

The system role should establish that the local model is a PEIS draft planner; it may use only capabilities in the current session snapshot; it must not invent actions, fields, or execution domains; it must return only the required structured candidate; and it must not use unsupported assumptions to fill gaps.

The historical conversation explicitly states that the prompt pack is supportive, not the only defense. The machine-readable action surface and validator remain the hard boundary.

### 2.3 Retrieval corpus

The historical corpus is small, curated, and typed. It has three logical partitions:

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

The historical retrieval rule is to prefer exact-match and type-based retrieval over semantic sprawl. Broad raw execution history and raw conversation dumps are not authoritative planning inputs and must not be injected wholesale.

### 2.4 Learning without authority leakage

Successful plans, failure cases, and correction examples may improve future grounding.

They remain instructional, not authoritative:

- a validated example does not replace the current schema or policy;
- a failure example does not become a valid plan;
- a correction example does not authorize its corrected action;
- no example can expand the current capability snapshot;
- only current PEIS contracts and validation determine legality.

### 2.5 Deterministic target

The target is the validated plan envelope under identical validated inputs, not necessarily byte-identical raw model tokens.

The relevant inputs include normalized request, capability inventory snapshot, policy snapshot, grounding corpus version, model identity, prompt-pack version, and schema versions. Retrieval selection and ordering must also be reproducible when retrieval affects output.

## 3. Authority and data classification

Every item supplied to the model must have an explicit class.

| Class | Examples | Effect |
|---|---|---|
| Governing contract | Plan/action schemas, policy, capability snapshot | Defines what is permitted |
| Behavioral instruction | Versioned prompt-pack components | Directs model behavior within governing constraints |
| Canonical reference context | Approved summaries of current schemas, policy and capabilities | Explains governing inputs; cannot change them |
| Instructional positive example | Validated plan, approved successful execution example | Demonstrates previously accepted patterns |
| Instructional negative example | PlanningFailureCase | Demonstrates a recorded failure and its validation reasons |
| Instructional correction example | PlanningCorrectionCase linked to its failure | Demonstrates a recorded correction and its validation outcome |
| Ephemeral context | Current normalized request and request-specific constraints | Applies only to the current evaluation |

Retrieved prose and examples must be explicitly labeled by class and provenance. The model must not be invited to treat all context as equal-authority text.

## 4. PromptPackManifest

### 4.1 Purpose

A PromptPackManifest identifies the exact immutable prompt components used to construct the model input for a planning session.

A version string alone is insufficient. It must resolve to a manifest that identifies the exact component bytes and their content hashes.

### 4.2 Historically established requirements

- Prompt packs are versioned.
- The prompt-pack version is bound into PlanningSessionSnapshot and Lock 16 DeterminismEnvelope.
- The pack includes the system role contract, output schema instructions, capability constraints, and grounding/rendering rules.
- Prompt construction is deterministic.
- Prompt text cannot override schemas, policy, or the frozen allowed-action surface.
- A behavior-affecting prompt change requires a new version and a new planning evaluation context.
- The prompt pack is subordinate to canonical machine-readable contracts.

The historical record does not define every manifest field or a complete final JSON Schema. The following schema is a proposed minimum, not a claim that all field names were historically locked.

### 4.3 Proposed manifest shape

```json
{
  "schema_version": 1,
  "artifact_type": "prompt_pack_manifest",
  "prompt_pack_version": "pp_<immutable_version>",
  "content_hash": "sha256:<digest>",
  "components": [
    {
      "name": "system_role",
      "path": "system_role.txt",
      "content_hash": "sha256:<digest>"
    },
    {
      "name": "capability_usage_rules",
      "path": "capability_usage_rules.txt",
      "content_hash": "sha256:<digest>"
    },
    {
      "name": "domain_invention_prohibition",
      "path": "domain_invention_prohibition.txt",
      "content_hash": "sha256:<digest>"
    },
    {
      "name": "output_contract",
      "path": "output_contract.txt",
      "content_hash": "sha256:<digest>"
    },
    {
      "name": "ambiguity_policy",
      "path": "ambiguity_policy.txt",
      "content_hash": "sha256:<digest>"
    },
    {
      "name": "examples_manifest",
      "path": "examples_manifest.json",
      "content_hash": "sha256:<digest>"
    }
  ],
  "plan_schema_version": 1,
  "action_schema_version": 1
}
```

This is a proposed starting contract. Component names, paths, hash algorithm, and additional metadata must be finalized against the repository's canonical artifact conventions before formal schema adoption.

### 4.4 Required invariants

1. A prompt-pack version resolves to exactly one immutable manifest.
2. Every listed component exists and its content hash verifies.
3. The manifest content hash is calculated from canonical manifest content and exact component bytes, excluding non-identity timestamps and diagnostics.
4. Components are assembled in a deterministic, explicitly defined order.
5. No unlisted prompt file may silently influence the generated prompt.
6. A changed behavior-affecting component requires a new prompt-pack version and identity.
7. A prior prompt pack remains retrievable for replay of an earlier evaluation.
8. A prompt pack cannot expand capabilities, relax policy, change schemas, grant authorization, or override user intent.
9. The session snapshot and determinism envelope must bind the exact prompt pack used.

### 4.5 Prompt component responsibilities

**System role**
- Defines the local model as a bounded PEIS draft generator.
- States that model output is untrusted candidate material.
- Prohibits claims of authority, validation, or execution.

**Capability usage rules**
- Restricts action selection to the session-bound capability inventory.
- Requires canonical action identifiers.
- Prohibits aliases unless a separately governed deterministic alias map permits them.

**Domain invention prohibition**
- Prohibits invented action types, domains, schema fields, tools, and implicit capabilities.
- Requires uncertainty or omission rather than unsupported invention, using only behavior permitted by the output schema.

**Output contract**
- Defines the exact output structure, field types, required fields, allowed enums, and serialization rules.
- Must be generated from or checked against the canonical schema rather than maintained as an inconsistent parallel authority.

**Ambiguity policy**
- Defines how the model represents ambiguity within the allowed contract.
- Must not instruct the model to guess, invent missing context, or make a decision reserved for the user or PEIS.

**Examples manifest**
- Identifies the approved instructional examples or example-set reference.
- Must not become an alternate source of action legality.

## 5. GroundingCorpusManifest

### 5.1 Purpose

The GroundingCorpusManifest identifies the exact canonical inputs and eligible instructional material available to a planning evaluation.

A corpus version is an immutable, verifiable view of its source artifacts and curation rules. It is not simply a directory name or a live query against whatever files happen to exist.

### 5.2 Proposed manifest shape

The historical design names the GroundingCorpusManifest and requires a versioned grounding corpus, but does not provide a complete field-level JSON Schema. A proposed minimum is:

```json
{
  "schema_version": 1,
  "artifact_type": "grounding_corpus_manifest",
  "grounding_corpus_version": "gc_<immutable_version>",
  "content_hash": "sha256:<digest>",
  "canonical_inputs": [
    {
      "artifact_type": "plan_schema",
      "artifact_id": "schema_<id>",
      "content_hash": "sha256:<digest>"
    },
    {
      "artifact_type": "action_schema",
      "artifact_id": "schema_<id>",
      "content_hash": "sha256:<digest>"
    },
    {
      "artifact_type": "capability_inventory_snapshot",
      "artifact_id": "cap_<id>",
      "content_hash": "sha256:<digest>"
    },
    {
      "artifact_type": "policy_snapshot",
      "artifact_id": "pol_<id>",
      "content_hash": "sha256:<digest>"
    }
  ],
  "instructional_example_set_ids": [],
  "curation_policy_version": "curation_<version>",
  "created_at_utc": "timestamp"
}
```

This proposed shape is not a historically locked schema. Its final fields and references must align with the canonical schema, policy, capability, artifact, and manifest models.

### 5.3 Corpus invariants

- The manifest identifies every canonical input that influences grounding.
- Every reference resolves to the expected artifact type and immutable identity.
- Canonical input content hashes are verified before use.
- Instructional examples are referenced through governed example-set manifests.
- The corpus version is immutable.
- A material change in canonical inputs, eligible example membership, or behavior-affecting curation policy creates a new corpus version.
- A corpus cannot silently incorporate newly written artifacts after its version is established.
- The corpus manifest records provenance; it does not grant authority to instructional content.

## 6. Curated example sets and learning lifecycle

### 6.1 Persistence is not automatic promotion

Writing an artifact to durable storage does not automatically make it eligible for model retrieval.

PEIS must distinguish at least these states:

1. persisted;
2. schema- and integrity-verified;
3. eligible for instructional use;
4. selected into a specific immutable example set;
5. excluded or quarantined.

The state and reason for exclusion must be explicit and auditable.

### 6.2 Positive examples

A validated plan may be considered for positive instructional use only after:

- its artifact schema validates;
- its deterministic identity and content hash verify;
- its session and determinism references resolve;
- its validation result is an accepted state;
- its capability and policy bindings are internally consistent;
- any required lineage and provenance checks pass;
- the applicable curation policy permits its use.

A validated plan is still not authority for a future request. The current session's schema, policy, and capability inventory remain controlling.

Successful execution artifacts may be included only when relevant and explicitly approved by the applicable curation policy. Execution success does not override current policy or capability restrictions.

### 6.3 Negative examples

A PlanningFailureCase may be selected as a negative example only if its original failure classification and validation errors are preserved.

A failure example must never be rendered as an accepted plan. Its compact representation must make the failure status unmistakable and retain its source artifact ID.

Failure examples are useful to teach the model which structures or actions were rejected, but they do not define the complete list of prohibited behavior and cannot replace the validator.

### 6.4 Correction examples

A PlanningCorrectionCase may be selected only if:

- the referenced original failure exists;
- the original output matches the failure artifact;
- the corrected output is retained in its canonical field;
- the corrected output passed PEIS validation under the recorded context;
- the correction type and validation result are preserved;
- the correction-to-failure lineage verifies;
- the correction remains instructional, not authoritative.

A correction must not be detached from its originating failure. Retrieval must not infer corrected content from unrelated fields or silently omit a malformed correction.

### 6.5 Curation authority and policy

The historical material establishes that examples are curated and instructional, but does not fully lock the actor/workflow responsible for every promotion decision or a complete curation policy schema.

The implementation must therefore define, before claiming full automation:

- who or what is authorized to approve an artifact for instructional use;
- whether approval is automatic under deterministic eligibility rules, human-reviewed, or a combination;
- how exclusions and quarantines are recorded;
- how an example set is versioned and frozen;
- how superseded or revoked examples are handled without mutating historical sets;
- whether and how sensitive or irrelevant payload fields are removed while preserving provenance and validation meaning.

These details are open implementation/governance decisions. They must not be silently invented and represented as historically agreed.

## 7. Deterministic retrieval and RetrievalSet identity

### 7.1 Retrieval is typed and bounded

The retrieval layer selects a small, request-relevant set of approved artifacts. It does not dump all prior chats, all stored artifacts, or an unbounded execution history into the prompt.

The historical preference is exact-match and type-based retrieval over semantic sprawl.

Examples:

- test-related requests select eligible examples tied to the permitted test capability;
- repository-review requests select examples tied to the applicable repository-review capability;
- file-operation requests select only examples using relevant, currently permitted capabilities;
- unknown action domains are never introduced merely because an example mentions them.

### 7.2 Eligibility before ranking

Retrieval must apply eligibility filters before relevance ranking.

An artifact is not eligible merely because its text resembles the current objective. It must first pass schema, identity, lineage, context, classification, and curation-policy checks.

Only then may the retrieval policy rank eligible examples.

### 7.3 Deterministic selection inputs

For a fixed retrieval result, PEIS must bind at least:

- normalized request or stable request classification;
- grounding corpus version;
- curated example-set IDs;
- eligible artifact IDs and their verified identities;
- retrieval algorithm/version;
- ranking configuration;
- filtering/eligibility policy version;
- maximum counts and category quotas;
- tie-breaking rules;
- any embedding model/version and retrieval parameters, if semantic retrieval is used.

The same bound inputs must produce the same ordered selected artifact IDs.

Filesystem iteration order, unbound timestamps, random sampling, and nondeterministic tie-breaking are prohibited.

### 7.4 RetrievalSet manifest

The historical design requires retrieval-set identity to be bound when retrieval influences output. It does not recover a complete locked field-level RetrievalSet schema.

A proposed minimum is:

```json
{
  "schema_version": 1,
  "artifact_type": "planning_retrieval_set",
  "retrieval_set_id": "rs_<deterministic_id>",
  "grounding_corpus_version": "gc_<version>",
  "request_classification": "string",
  "retrieval_policy_version": "retrieval_<version>",
  "ranking_algorithm_version": "string",
  "parameters": {
    "max_validated_examples": 1,
    "max_failure_examples": 1,
    "max_correction_examples": 1
  },
  "selected_examples": [
    {
      "artifact_type": "validated_plan",
      "artifact_id": "vplan_<id>",
      "content_hash": "sha256:<digest>",
      "rank": 1
    }
  ],
  "content_hash": "sha256:<digest>"
}
```

The shape is proposed, not historically locked. The final schema must preserve exact artifact type, identity, order, provenance, and all behavior-affecting retrieval parameters.

### 7.5 Retrieval and determinism envelope

When retrieval influences model output, the applicable determinism envelope must bind the retrieval set ID and the required retrieval model/version/parameters under Lock 16.

A new retrieval result set is a new evaluation input. It must not be described as the same evaluation merely because the natural-language request is unchanged.

## 8. Grounding package and prompt assembly

The runtime should compile the verified session-bound inputs into a typed grounding package before prompt construction.

The logical sections are:

1. session and provenance identifiers;
2. machine-readable allowed action surface;
3. plan/action schema contract;
4. policy constraints or approved policy summary;
5. validated positive examples;
6. failure negative examples;
7. correction examples;
8. normalized planning request.

The package must preserve each section's authority class and source IDs.

### 8.1 Assembly precedence

The effective model input must preserve the precedence:

- machine-readable schemas and capability constraints are the governing action surface;
- role and output instructions explain how to draft within that surface;
- retrieved content is labeled instructional and subordinate.

A prompt builder must not hard-code an independent action list that can drift from the session-bound capability snapshot. Allowed actions must be rendered from the verified snapshot supplied to the current session.

### 8.2 Deterministic rendering

For identical verified inputs, prompt construction must produce identical bytes.

This requires:

- stable component order;
- stable serialization of machine-readable contracts;
- deterministic example ordering;
- explicit omission/null handling;
- stable text encoding and newline policy;
- no current-time values, random identifiers, or environment-dependent data in the prompt unless explicitly bound;
- a reproducible record of the final prompt hash or equivalent prompt-input identity.

The prompt hash is useful evidence but does not replace the prompt-pack manifest or the determinism envelope.

## 9. Current repository implementation audit

This is a source-level audit of the current default branch. It does not claim that tests were run during this document recovery.

### 9.1 Existing components

| Component | Source | Finding |
|---|---|---|
| Prompt builder | `src/peis/planning/prompt_pack.py` | Present; assembles a prompt from a version string and grounding dictionary |
| Retrieval service | `src/peis/planning/retrieval.py` | Present; reads validated, failure, and correction artifacts |
| Draft integration | `src/peis/planning/draft.py` | Present; calls retrieval, builds prompt, invokes model |
| Artifact persistence | `src/peis/planning/artifact_store.py` | Present; basic JSON persistence for three planning artifact classes |
| Session snapshot | `src/peis/planning/snapshot.py` | Present; records prompt-pack and grounding-corpus version strings |
| Schema/lifecycle documentation | `docs/PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md`, `docs/PLANNING_ARTIFACT_PERSISTENCE_AND_RETRIEVAL_LIFECYCLE.md` | Present; documents intended contracts and known gaps |

### 9.2 Material gaps and defects

1. **No PromptPackManifest implementation was found.** The prompt builder accepts a version string but does not resolve an immutable manifest or verify component hashes.
2. **No versioned prompt component directory was found.** The historical component layout is documented, but the repository tree contains only the Python prompt builder.
3. **Prompt content is hard-coded in Python.** Role text, output shape, action names, routing examples, and one-step instruction are embedded in `prompt_pack.py`.
4. **The hard-coded action list is not session-bound.** It lists `run_pytest`, `identify_next_task`, `summarize_current_blocker`, and `review_repo_state` rather than rendering the verified capability inventory snapshot.
5. **Prompt pack version is only a label.** A version string is inserted into the prompt; there is no content-addressed bundle or manifest-backed version resolution.
6. **No GroundingCorpusManifest implementation was found.** The repository does not demonstrate an immutable corpus manifest that identifies canonical sources and eligible instructional sets.
7. **No curated example-set manifest was found.** The snapshot records set ID strings, but there is no corresponding set artifact shown in the inspected tree.
8. **No RetrievalSet manifest or persisted retrieval-set identity was found.** Retrieval returns a context dictionary without persisting selected IDs, ranking policy, parameters, or order as an immutable artifact.
9. **Retrieval does not enforce corpus eligibility.** It reads all stored validated plans, failures, and corrections, with no demonstrated curation/quarantine or verified-manifest gate.
10. **Failure selection is not relevance-based.** It sorts by stable artifact ID and takes a suffix; the comment calls this “most recent,” but ID ordering is not a reliable recency measure.
11. **Correction selection is ID-order based.** It does not demonstrate a governed relevance/diversity policy.
12. **Failure compaction uses the wrong source field.** It fills the compact `raw_output` from `normalized_output`, potentially losing the exact original raw model output.
13. **Correction compaction does not match the persisted shape.** It looks for corrected plan data under `validation_result.plan`, while the artifact store writes a separate `corrected_output` field.
14. **Source artifact IDs are dropped from compact examples.** The grounding context does not retain enough provenance to trace each injected example back to its immutable artifact.
15. **No retrieval integrity verification is demonstrated.** The service does not verify schemas, deterministic IDs, content hashes, or lineage before injecting examples.
16. **Prompt assembly uses Python string representations for grounding values.** It interpolates dictionaries/lists with f-strings rather than a versioned canonical serialization contract.
17. **No explicit prompt-rendering hash or reproducibility test was found.**
18. **No prompt/corpus/retrieval test suite was found** in the inspected planning source tree to prove deterministic rendering, eligibility filtering, provenance preservation, or authority separation.

### 9.3 Accurate status

The repository has a functional first-pass prompt builder and retrieval selector. It does not yet have a manifest-backed prompt pack, immutable grounding corpus, governed curation workflow, or persisted deterministic retrieval set.

The accurate finding is:

> PEIS can assemble a prompt from a version label and retrieve basic examples from its planning artifact store. The current implementation does not yet prove which immutable prompt components or curated corpus were used, does not bind the selected example set as a versioned retrieval artifact, and contains field-mapping and provenance defects in example compaction. The hard-coded action vocabulary is not bound to the session capability snapshot.

## 10. Required implementation sequence

Implementation should proceed in this dependency order:

1. Finalize the PromptPackManifest field contract and strict schema.
2. Create immutable prompt component files matching the recovered role, capability, domain-invention, output, ambiguity, and examples responsibilities.
3. Implement manifest generation, canonical hashing, component verification, and immutable prompt-pack resolution.
4. Replace hard-coded action lists with the verified session-bound CapabilityInventorySnapshot.
5. Ensure prompt instructions and machine-readable schema/action constraints cannot drift or contradict one another.
6. Finalize GroundingCorpusManifest schema and canonical source-reference model.
7. Define curation policy and example eligibility states, including explicit authority/approval responsibilities.
8. Create immutable curated example-set manifests for validated, failure, and correction examples.
9. Repair artifact-store integrity and lineage prerequisites required by retrieval.
10. Correct failure and correction compaction to use canonical persisted fields and preserve source artifact IDs.
11. Implement eligibility filtering before ranking and reject corrupt, dangling, unverified, or quarantined examples.
12. Define and implement deterministic typed retrieval and ranking policy.
13. Persist a RetrievalSet manifest with selected artifact IDs, exact ordering, ranking/eligibility policy, corpus version, and parameters.
14. Bind prompt pack, corpus version, curated example sets, and retrieval-set identity into the PlanningSessionSnapshot and applicable DeterminismEnvelope.
15. Implement deterministic typed grounding-package construction and prompt rendering.
16. Add automated tests for manifest integrity, version immutability, curation eligibility, source provenance, deterministic selection, prompt byte stability, and authority precedence.
17. Add end-to-end replay tests proving the same bound inputs reconstruct the same grounding package and prompt, and that a changed input produces a new evaluation identity.

## 11. Acceptance criteria

This subsystem is complete only when:

- prompt packs are immutable, versioned, manifest-backed bundles;
- every prompt component is identified and hash-verified;
- prompt construction is deterministic and replayable;
- the prompt pack cannot override schemas, policy, capability inventory, or user authority;
- allowed action vocabulary is derived from the verified session-bound capability snapshot;
- the grounding corpus has an immutable, versioned manifest;
- canonical inputs and instructional examples are separately classified;
- curation eligibility and exclusions are explicit and auditable;
- validated, failure, and correction examples preserve their distinct meanings;
- corrections retain verifiable links to their original failures;
- no unverified or ineligible artifact reaches model context;
- retrieval is typed, bounded, and deterministic;
- retrieval ranking and tie-breaking are versioned and reproducible;
- the exact selected retrieval set is persisted and bound into determinism context;
- compacted examples retain source IDs and necessary validation/provenance fields;
- no example can expand capability legality or become authoritative merely through retrieval;
- missing/corrupt manifests, components, or examples follow the applicable failure and HALT contracts;
- tests prove prompt, corpus, curation, retrieval, and replay invariants.

## 12. Unresolved decisions — not historically locked

The historical record does not fully settle the following implementation details:

1. The final PromptPackManifest JSON Schema and complete field list.
2. The final GroundingCorpusManifest JSON Schema and exact canonical source-reference model.
3. The final RetrievalSet manifest schema and hash algorithm.
4. The exact embedding/semantic retrieval technology, if any. Historical design permits narrow retrieval but does not require a specific vector database or embedding provider.
5. The precise curation approval workflow and responsible actor for each promotion class.
6. Retention, revocation, quarantine, and archival policies for instructional examples.
7. Whether curated sets are built entirely by deterministic policy, require human approval, or combine both.
8. The final prompt component file layout and exact canonical serialization/newline policy.

These details must be decided explicitly before implementation claims full conformance. Proposed schema fields in this document are not retroactively represented as historical locks.

---

**End of Prompt Pack, Grounding Corpus, and Curated Learning Lifecycle.**
