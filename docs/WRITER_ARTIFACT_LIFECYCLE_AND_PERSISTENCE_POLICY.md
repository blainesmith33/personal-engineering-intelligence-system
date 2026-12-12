# PEIS — Writer Artifact Lifecycle and Persistence Policy

**Document class:** Historical decision recovery, lifecycle specification, and implementation gap assessment  
**Version:** 1.0  
**Status:** Writer role and output-authority boundary recovered; separate writer/proposal store selected historically; retention and pruning policy unresolved; generic Writer subsystem not implemented in inspected repository  
**Scope:** Writer extraction, structuring, proposal generation, GA6/GA7 output classification, storage isolation, validation, promotion hand-off, retention, retrieval eligibility, and lifecycle governance  
**Related documents:**
- `docs/FORMAL_GOVERNANCE_LOCK_REGISTER.md`
- `docs/UNIVERSAL_DESIGN_DOCUMENT_v1.1.md`
- `docs/PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md`
- `docs/PLANNING_ARTIFACT_PERSISTENCE_AND_RETRIEVAL_LIFECYCLE.md`
- `docs/RELATIONSHIP_PERSISTENCE_AND_LIFECYCLE_POLICY.md`
- `docs/DETERMINISTIC_EXECUTION_AND_VALIDATION_CONTRACT.md`
- `docs/MULTI_AGENT_OPERATING_AND_CONFLICT_RESOLUTION_CONTRACT.md`
**Primary historical sources:**
- `extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md`
- `extracted_chats/PEIS Planning Review_69ce7d11-082c-83e8-9523-b2bf00c68cb2.md`
- `extracted_chats/PEIS - IMP_69c96f01-a78c-83e8-8dc6-56418406f6f4.md`
- `extracted_chats/PEIS - IMP cont a_69c9a38e-4114-83e8-87f4-5f888dce02a6.md`

---

## 1. Purpose and recovery status

The PEIS design defines a Writer subsystem whose role is extraction, structuring, and proposal generation. Its outputs are restricted to GA6 (inferred) and GA7 (generated). It cannot create authoritative objects.

The historical Project Index also records a decision to use a **separate writer/proposal store**. It explicitly leaves retention and pruning unresolved.

This document preserves that distinction:
- Writer role and output-authority restrictions are recovered design decisions.
- Separate writer/proposal storage is a recorded historical choice.
- Indefinite retention, garbage collection, pruning, and version-history policy are not finalized.
- The detailed lifecycle controls below are recommendations for implementation unless explicitly identified as recovered requirements.
- This document does not invent a new numbered governance lock.

## 2. Recovered Writer subsystem contract

### 2.1 Role

The Project Index's Writer Subsystem section, repeated in the Universal Design Document, specifies these responsibilities:

1. **Extraction** — identify candidate information from permitted source material.
2. **Structuring** — transform candidate information into typed, schema-oriented representations.
3. **Proposal** — emit proposed objects or claims for downstream validation and review.

The Writer is an information-production subsystem. It is not an authority-granting subsystem.

### 2.2 Output authority

The recovered rule is explicit:

- GA6 — inferred.
- GA7 — generated.

Writer output is limited to GA6/GA7. The Writer cannot create authoritative objects.

The broader identity-promotion doctrine requires the governed path:

`GA7 → GA6 → VALIDATED → GA0 / GA1 / GA2`

VALIDATED is a persisted transition artifact, not an authority class. It is mandatory proof for promotion and does not itself create authority.

The Writer must not:
- directly create GA0, GA1, or GA2 objects;
- treat generated or inferred output as authoritative because it appears plausible;
- promote its own output;
- bypass schema validation, evidence binding, conflict checks, or promotion;
- use persistence, retrieval, repetition, or human-readable presentation as a substitute for formal promotion.

### 2.3 Writer is not the validator or promotion engine

The Writer may prepare candidate artifacts for downstream processing. Validation determines whether an artifact satisfies its schema and governance constraints. The promotion engine applies the separate authority transition contract.

A Writer result that is structurally valid remains GA6 or GA7 until the applicable promotion process succeeds. A validation result alone does not silently change its authority class unless the explicit promotion contract authorizes the transition.

## 3. Storage decision recovered

The Project Index section **Writer Output Storage Location** records GA6 and GA7 as Writer outputs and asks whether they should be held in a separate writer artifact store, the same registry with authority tagging, or only ephemerally until promotion.

The later **Writer Artifact Lifecycle** section records the selected choice:

> Separate writer/proposal store.

This is the recovered storage decision. The current repository does not contain a corresponding generic Writer store implementation.

The separate store is an isolation boundary, not a grant of authority. It must not become an alternate authoritative registry. A writer artifact remains GA6/GA7 regardless of whether it is saved, indexed, retrieved, or referenced by another artifact.

The historical sources do not establish a final physical directory path, database technology, partitioning scheme, or storage engine for this store. Do not assume that the proposed initial directory tree is itself a finalized storage lock.

## 4. Writer artifact classes and separation from planning artifacts

The Writer subsystem and the planning draft pipeline are related but are not interchangeable.

| Artifact class | Purpose | Authority / status |
|---|---|---|
| Writer extraction output | Candidate information extracted from source material | GA6/GA7 according to the applicable origin/classification rule |
| Writer structured proposal | Typed candidate object or claim | GA6/GA7; non-authoritative |
| Writer proposal revision | New version/correction of a candidate proposal | Must retain lineage and non-authoritative status until governed promotion |
| Planning draft | Proposed plan produced by the planning pipeline | Untrusted draft; governed by planning schemas and lifecycle |
| PlanningFailureCase | Rejected planning draft plus failure evidence | Instructional/audit artifact; never an authority source |
| ValidatedPlanEnvelope | Accepted planning plan after planning validation | Validated planning artifact; not proof of execution authorization |
| VALIDATED transition artifact | Proof object required by the promotion doctrine | Transition evidence; not an authority class |
| Promoted object | Object whose authority transition has succeeded | Target authority class only after successful promotion |

The existing planning artifact store must not be relabeled as the generic Writer store simply because it persists drafts, failures, and corrections. Their schemas and purposes differ.

A planning draft that fails validation is handled under the planning failure lifecycle. A Writer proposal follows the Writer artifact and promotion lifecycle. Any integration between the two must be explicit and preserve each artifact's identity, source class, evidence, and lineage.

## 5. Required lifecycle boundaries

The following decomposition is a recommended implementation model consistent with the recovered role, authority, and storage decisions. It does not claim that each stage name was separately locked.

1. **Source acquisition:** identify permitted source material and its provenance.
2. **Extraction:** produce candidate information without asserting authority.
3. **Classification:** assign GA6 or GA7 according to the actual origin and applicable authority model.
4. **Structuring:** represent the candidate under a versioned schema.
5. **Validation:** check structure, provenance, evidence, and applicable invariants.
6. **Persistence:** write the candidate to the separate writer/proposal store, subject to the still-open retention and admission policy.
7. **Review and eligibility:** determine whether the proposal may be displayed, retrieved, curated, or submitted for promotion.
8. **Promotion hand-off:** submit the exact source artifact version to the separate governed promotion path when eligible.
9. **Supersession/correction:** create a linked new artifact rather than silently rewriting a persisted proposal.
10. **Retention disposition:** retain, archive, expire, or delete only under an approved policy.

A stage must not silently confer the authority of a later stage. In particular, successful extraction, structuring, validation, or persistence does not itself promote a Writer output.

## 6. Provenance and promotion hand-off

The promotion doctrine requires a persisted VALIDATED transition artifact containing, at minimum, the source object ID and source authority class (GA6/GA7), target authority class, explicit validation checks/results, evidence binding, policy snapshot, validator identity/type, conflict-check result/references, source version, schema version, and result status.

A promotion hand-off must therefore identify the exact immutable Writer artifact and version being evaluated. It must not point vaguely to "the latest proposal" or allow the source to change after validation.

The promotion engine must verify that:
- the source object exists and is of an allowed source class;
- the source version matches the version bound into the VALIDATED artifact;
- schema validation succeeded;
- evidence and policy bindings resolve and match;
- conflict checks satisfy the applicable authority rules;
- the determinism envelope is internally consistent;
- the requested target authority class is permitted;
- the VALIDATED result is `VALID`, not `INVALID` or `REQUIRES_REVIEW`.

Failure denies promotion. The Writer cannot override a failed check or manufacture a replacement VALIDATED artifact.

The detailed field contract remains governed by the canonical Validated Artifact specification and relevant locks; this document does not create a competing promotion schema.

## 7. Retrieval and use restrictions

The separate writer store may be used to locate and inspect proposals, but retrieval must preserve their non-authoritative status.

Recommended constraints:
- Every returned proposal retains its GA6/GA7 classification, schema version, source provenance, and artifact identity.
- Writer output must be clearly labeled as inferred or generated.
- Writer output may support exploratory analysis and proposal drafting only within the permissions of the applicable retrieval contract.
- Writer output must not substitute for authoritative evidence, policy, capability state, registry identity, or validated decision artifacts.
- Writer output must not independently drive authoritative decisions.
- A proposal cannot become eligible for promotion merely because retrieval returned it.
- Retrieval and curation must not erase failed, rejected, superseded, or unresolved status.
- A proposal's use in a later prompt or generated answer does not increase its authority.

The exact retrieval eligibility, indexing, retention-aware filtering, and corpus curation rules for generic Writer artifacts remain to be specified.

## 8. Retention and pruning — unresolved historical decision

The Project Index explicitly asks what the Writer store's retention policy should be and lists three questions:
- Persist indefinitely?
- Garbage-collect unpromoted artifacts?
- Retain versioned history always?

The recovered discussion later describes Writer artifact retention policy as an optional refinement/storage concern, not a correctness lock. No final choice is recorded.

Accordingly, none of the following is adopted by this document:
- indefinite retention of all proposals;
- automatic deletion of unpromoted artifacts;
- retention of every revision forever;
- time-to-live or age-based expiration;
- storage quotas or size-based pruning;
- deletion immediately after successful promotion.

These decisions must be made explicitly. Retention must preserve the evidence and lineage required by any applicable promotion, audit, conflict, or legal obligation. A promoted object must retain a resolvable reference to the exact Writer source artifact and version used for promotion, even if the source's payload is later archived under an approved policy.

Before enabling automated pruning, define:
1. retention classes for GA6 and GA7;
2. treatment of promoted versus unpromoted artifacts;
3. treatment of rejected, invalid, duplicate, and superseded proposals;
4. minimum lineage and evidence retention;
5. archive versus deletion semantics;
6. tombstone and audit-reference requirements;
7. restoration and legal-hold behavior;
8. whether retrieval indexes are rebuilt or tombstoned when a source artifact is archived/deleted.

No retention duration or deletion schedule is inferred here.

## 9. Current repository implementation assessment

This assessment is based on inspection of the current default-branch repository tree and relevant source/documentation files. It is not a claim that tests were executed.

### 9.1 Present foundations

| Component | Repository evidence | Finding |
|---|---|---|
| GA authority doctrine | `docs/UNIVERSAL_DESIGN_DOCUMENT_v1.1.md` and Project Index | Writer output restricted to GA6/GA7; no authoritative creation |
| Promotion doctrine | `docs/FORMAL_GOVERNANCE_LOCK_REGISTER.md` | Locks 8 and 9 document the governed promotion boundary |
| Validated artifact contract | `docs/PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md` | Planning-specific and promotion-related artifact requirements are documented |
| Planning draft pipeline | `src/peis/planning/` | Present; separate planning workflow, not the generic Writer subsystem |
| Planning artifact store | `src/peis/planning/artifact_store.py` | Present; persists planning validated-plan, failure, and correction records |
| Generic Writer subsystem | No Writer implementation path found in inspected `src/peis/` tree | Not implemented |
| Generic Writer schema/store | No Writer-specific schema or store found in inspected tree | Not implemented |
| Writer-specific tests | No Writer-specific test files found in inspected tree | Not implemented |

### 9.2 Missing implementation

The inspected repository does not demonstrate:
- generic Writer extraction, structuring, and proposal APIs;
- GA6/GA7 source classification enforcement for Writer records;
- the separate writer/proposal store;
- a Writer artifact schema and deterministic identity contract;
- immutable proposal versioning and collision handling;
- evidence/provenance validation specific to Writer outputs;
- retrieval eligibility filtering for Writer artifacts;
- an exact-version promotion hand-off;
- correction and supersession lineage for Writer proposals;
- retention, archival, pruning, deletion, and tombstone enforcement;
- Writer-specific unit, integration, or lifecycle tests.

The presence of planning draft code is not evidence that these generic Writer requirements are implemented.

### 9.3 Accurate implementation conclusion

PEIS has a documented Writer role and a clear non-authoritative output boundary. The historical design selects a separate writer/proposal store, but explicitly leaves its retention policy unresolved. The inspected repository has planning-specific draft and artifact persistence components, but no generic Writer subsystem or separate Writer artifact store.

## 10. Recommended implementation sequence

1. Recover any fuller original Writer lock text beyond the Project Index and Universal Design summary, if it exists in the available historical corpus.
2. Confirm that the separate writer/proposal store remains the intended storage boundary.
3. Decide the open retention policy before implementing automated deletion or pruning.
4. Define the Writer artifact taxonomy and schema, distinguishing extracted facts, inferred claims, generated proposals, revisions, and promotion references as appropriate.
5. Define deterministic artifact identity, immutable versioning, provenance, evidence binding, and schema compatibility.
6. Define explicit GA6/GA7 classification rules and prohibit Writer-origin GA0/GA1/GA2 output.
7. Define retrieval/display/curation eligibility for non-authoritative proposals.
8. Define the exact-version hand-off to the existing VALIDATED/promotion process.
9. Define correction, supersession, archive, deletion, tombstone, and lineage semantics.
10. Implement the separate store and Writer service only after these contracts are approved.
11. Add tests proving that persistence and retrieval never elevate authority, that promotion binds to an exact immutable source version, and that retention cannot break required provenance or audit lineage.

## 11. Decisions and status register

| Requirement / decision | Recovered status |
|---|---|
| Writer role: extraction, structuring, proposal | Locked in Project Index / Universal Design summary |
| Writer outputs limited to GA6/GA7 | Locked in Project Index / Universal Design summary |
| Writer cannot create authoritative objects | Locked in Project Index / Universal Design summary |
| Separate writer/proposal store | Selected in historical Project Index |
| Physical storage path and technology | Not finalized in recovered source |
| Generic Writer artifact schema | Not found / not finalized |
| Retention duration | Open |
| Garbage collection of unpromoted artifacts | Open |
| Version-history retention | Open |
| Archive/deletion/tombstone semantics | Not finalized |
| Retrieval eligibility and curation policy for Writer artifacts | Not fully specified |
| Exact-version Writer-to-promotion interface | Required by promotion doctrine; generic Writer integration not implemented |
| Generic Writer service/store/tests | Not implemented in inspected tree |

The retention decision is explicitly described in the historical Project Index as a storage concern rather than a core correctness lock. It still must be decided before automated retention behavior is implemented.

---

**End of Writer Artifact Lifecycle and Persistence Policy.**
