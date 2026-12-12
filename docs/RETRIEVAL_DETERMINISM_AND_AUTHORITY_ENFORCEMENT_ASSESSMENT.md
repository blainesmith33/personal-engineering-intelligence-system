# PEIS — Retrieval Determinism and Authority Enforcement Assessment

**Document class:** Historical lock recovery, retrieval contract reconciliation, and implementation gap assessment  
**Version:** 1.0  
**Status:** Lock 11 is finalized and binding; planning retrieval design is documented; current retrieval implementation is rudimentary and does not demonstrate full authority, eligibility, provenance, or deterministic-set enforcement  
**Scope:** Query/operation classification, source and authority eligibility, corpus partitions, typed retrieval, ranking and tie-breaking, retrieval-set identity, provenance, compaction, restricted responses, hard failures, and retrieval integrity  
**Related documents:**
- `docs/FORMAL_GOVERNANCE_LOCK_REGISTER.md`
- `docs/PLANNING_ARTIFACT_PERSISTENCE_AND_RETRIEVAL_LIFECYCLE.md`
- `docs/PROMPT_PACK_GROUNDING_CORPUS_AND_CURATED_LEARNING_LIFECYCLE.md`
- `docs/DETERMINISTIC_EXECUTION_AND_VALIDATION_CONTRACT.md`
- `docs/CAPABILITY_INVENTORY_AND_SESSION_SNAPSHOT_GOVERNANCE.md`
- `docs/DETERMINISM_ENVELOPE_IMPLEMENTATION_AND_VERIFICATION_ASSESSMENT.md`
**Primary historical sources:**
- `extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md`
- `extracted_chats/PEIS Planning Review_69ce7d11-082c-83e8-9523-b2bf00c68cb2.md`
- `extracted_chats/PEIS Environment Design_69c9e242-3c84-83e8-892b-6d71f5fdb7b9.md`

---

## 1. Executive finding

PEIS has a finalized, binding retrieval-failure rule in **Lock 11** and a detailed planning retrieval lifecycle. The central doctrine is:

**Authority determines which sources may be used. Retrieval selects and packages eligible information; it does not create authority.**

Lock 11 establishes two outcomes:
- Authoritative or decision-bearing operations must hard-fail when required sources/surfaces are disallowed or unavailable.
- Supporting or exploratory operations may return a restricted response using only allowed sources, but must explicitly declare restriction and incompleteness.

The planning corpus design further separates authoritative canonical inputs from instructional examples and session-relevant examples. Prior validated plans, failures, and corrections may inform a draft, but cannot define policy, expand capabilities, authorize actions, or override the current session's schemas and authority rules.

The current `src/peis/planning/retrieval.py` is only a first-pass example selector. It reads all three artifact directories, performs simple keyword overlap for validated plans, orders failure/correction examples by ID, and compacts examples without retaining their source IDs or full provenance. It does not build a versioned retrieval-set manifest, enforce the complete eligibility policy, or classify missing-source behavior under Lock 11.

**Accurate conclusion:** PEIS has the retrieval authority doctrine and a rudimentary planning retrieval implementation. The inspected repository does not demonstrate complete retrieval authority enforcement or deterministic retrieval-set construction.

## 2. Recovered authority doctrine

### 2.1 Retrieval is not an authority source

The planning lifecycle explicitly defines retrieval as a context-construction service, not an authority source or general-purpose memory dump.

Retrieval may:
- find eligible records;
- select relevant examples;
- compact permitted fields;
- provide source IDs and corpus provenance;
- condition a generated draft or support exploratory information.

Retrieval may not:
- define or change identity;
- define or change policy;
- create authoritative internal decisions;
- promote a plan or object;
- expand the current capability inventory;
- replace canonical schemas or policy;
- override evidence requirements or validation;
- elevate a GA6/GA7 inferred/generated artifact;
- convert an instructional example into a governing contract.

A retrieved artifact retains its original class, authority, validation outcome, and provenance. Retrieval, repetition, relevance score, or inclusion in a prompt does not change those properties.

### 2.2 Authority classes and source eligibility

The planning design identifies three logical corpus partitions:

| Partition | Contents | Authority effect |
|---|---|---|
| Authoritative canonical inputs | Plan/action schemas, capability inventory snapshot, current policy snapshot, prompt-pack metadata | Governing inputs; define permitted behavior |
| Instructional examples | Validated plans, correction examples, failure examples | Informational only; do not govern |
| Session-relevant examples | Small selected subset of approved instructional examples for the current request class | Context only; no new authority |

Canonical inputs govern. Instructional examples inform. Session-relevant examples are selected from the approved instructional corpus and do not create another authority layer.

The exact source eligibility for a query must be derived from the operation's required authority and the current policy/session bindings. A source must not become eligible merely because it is retrievable or textually relevant.

### 2.3 Current-session authority wins

Retrieval may condition a draft, but only the current session's bound:
- schema;
- policy snapshot;
- capability inventory snapshot;
- validator;
- authority rules;

determine whether the draft is valid.

Historical examples are subordinate to these current canonical inputs. If an example conflicts with the current schema, policy, or capability snapshot, the current canonical input controls and the example must not be followed.

## 3. Lock 11 — retrieval failure behavior

Lock 11 is recorded in `docs/FORMAL_GOVERNANCE_LOCK_REGISTER.md` as **finalized and binding**. The original Project Index contains the full finalized wording.

### 3.1 Authoritative and decision-bearing operations

These include operations affecting:
- GA0 identity;
- GA1 policy;
- GA2 internal authoritative decisions;
- promotion eligibility or execution;
- canonical registry state;
- evidence-bound decision artifacts;
- conflict resolution;
- stop-state transitions.

If a required retrieval surface or source is disallowed or unavailable, the system must **HARD FAIL**.

Required behavior:
1. Stop the retrieval/decision operation.
2. Emit a persisted retrieval-failure artifact.
3. Mark the result blocked or unresolved.
4. Require escalation or human intervention for continuation.

Prohibited behavior:
- partial answers from remaining allowed sources;
- substitution with lower-authority data;
- inference around missing evidence;
- silent degradation;
- implicit broadening or downgrading of the required authority.

The failure artifact's recovered minimum fields are:
- deterministic retrieval-failure ID;
- query-analysis ID;
- operation class;
- requested, allowed, and disallowed surfaces;
- failure reason;
- HARD_FAIL result status;
- policy snapshot ID;
- occurrence timestamp.

### 3.2 Supporting, exploratory, and non-authoritative operations

These include informational retrieval, recommendations, exploratory queries, Writer support, non-binding technical lookup, and contextual assistance.

A restricted response is permitted when some required sources/surfaces are unavailable or disallowed, but only using allowed sources.

The response must explicitly state:
- `scope_restricted = true`;
- `authoritative_complete = false`;
- the restriction reason;
- that the result is incomplete/non-authoritative where applicable.

It must not imply complete coverage or elevate its authority.

### 3.3 Deterministic classification

The system classifies the operation/query before retrieval. Identical query analysis, authority requirement, policy snapshot, source eligibility, and surface availability must produce the same hard-fail or restricted-response classification.

There is no discretionary “best effort” fallback for an authoritative flow.

## 4. Retrieval selection contract

The historical retrieval principle is:

> Prefer exact-match and type-based retrieval over semantic sprawl.

Examples recovered from the planning lifecycle:
- A test-related request retrieves only validated examples using the permitted test capability.
- A file-operation request retrieves examples tied to relevant approved capabilities.
- An unknown action/domain cannot be introduced because a retrieved example happened to mention it.
- Failure examples expose their failure type and relevant validation errors.
- Correction examples preserve the relationship between the failed and corrected output.

Retrieval must be small, curated, typed, and relevant. Dumping all prior conversations or all artifacts into model context is prohibited.

### 4.1 Eligibility before ranking

Ranking must only occur after eligibility checks. The service must not rank disallowed, invalid, corrupt, superseded, quarantined, or otherwise excluded records and then allow relevance to override their ineligibility.

The lifecycle contract identifies minimum retrieval eligibility:
- artifact is in the approved corpus;
- content and deterministic identity verify;
- artifact is not excluded, quarantined, or superseded under explicit corpus policy.

Curation additionally requires appropriate schema validity, deterministic identity, resolvable lineage, and the correct validation outcome.

### 4.2 Ranking and tie-breaking

For identical:
- query/request classification;
- corpus manifest/version;
- artifact set;
- eligibility rules;
- ranking configuration;
- retrieval parameters;

the retrieval service must return the same ordered artifact set.

Tie-breaking must be explicit and stable, such as deterministic artifact-ID ordering. Filesystem enumeration order and timestamps alone are not acceptable tie-breakers.

If semantic retrieval is later introduced, its embedding model/version, ranking algorithm, parameters, and deterministic tie-breaking must be bound. A vector score alone is not a reproducible retrieval contract.

### 4.3 Retrieval-set identity

When retrieval affects model output, the retrieval-set ID and relevant retrieval parameters must be bound into the planning session/determinism context.

The prompt-pack lifecycle document provides a proposed—not historically locked—minimum RetrievalSet manifest with:
- retrieval-set ID;
- grounding corpus version;
- request classification;
- retrieval policy version;
- ranking algorithm version;
- selection parameters;
- selected artifact type, ID, content hash, and rank;
- manifest/content hash.

The exact field-level schema is not historically finalized. The final implementation must preserve artifact type, identity, order, provenance, and every behavior-affecting retrieval parameter.

A changed retrieval result set is a changed evaluation input, even when the natural-language request is unchanged.

## 5. Provenance and compaction

Retrieved artifacts must be compiled into a typed, compact grounding package. Typical sections include:
- session and provenance identifiers;
- allowed actions;
- schema contract;
- policy constraints;
- validated positive examples;
- failure negative examples;
- correction examples;
- normalized current request.

The package must preserve:
- source artifact IDs;
- artifact type;
- authority/validation class;
- corpus and version provenance;
- lineage between a failure and its correction;
- selected ordering/rank where it affects model input.

Compaction may remove irrelevant payload fields, but must not remove information needed to distinguish a validated example from a failure or correction. The model must be explicitly told that examples are instructional and cannot override current canonical schemas, policy, or frozen capability inventory.

## 6. Retrieval integrity and failure behavior

The planning lifecycle requires typed retrieval operations, including:
- read by artifact ID;
- list by artifact type;
- resolve lineage;
- verify artifact;
- build a retrieval set under a versioned policy;
- read exact snapshots/manifests.

Read operations must verify artifact type and identity. Malformed records must not be silently skipped and treated as though the corpus were complete.

Recovered failure behaviors include:
- missing required snapshot: do not start model generation;
- policy/capability/prompt-manifest hash mismatch: reject the context;
- invalid artifact JSON: quarantine/report integrity failure and do not inject it;
- deterministic ID collision with different content: reject and escalate as integrity failure;
- correction referencing missing failure: reject correction artifact;
- required retrieval index unavailable: follow Lock 11;
- incomplete corpus: do not claim complete retrieval or silently substitute unrelated examples;
- interrupted write: do not expose partial artifact as complete;
- failed persistence: do not claim durable storage or retrieval eligibility.

Authoritative or decision-bearing flows must hard-fail when required sources/surfaces are unavailable. Supporting/exploratory flows may proceed only where Lock 11 permits, with restrictions declared.

## 7. Current repository implementation audit

This assessment is based on static inspection of the current default-branch source and documentation. It does not claim tests were executed.

### 7.1 Present implementation

File: `src/peis/planning/retrieval.py`

The current `PlanningRetrieval`:
1. Loads all validated plans, failure cases, and correction cases from the planning store.
2. Selects validated plans using keyword overlap between the request objective and stored plan objective.
3. Sorts validated results by descending overlap score and stable artifact ID.
4. Selects failure examples using stable-ID sorting and takes the final `k`.
5. Selects correction examples using stable-ID sorting and takes the first `k`.
6. Compacts selected records into a context dictionary.

This is a first-pass selector, not a complete governed retrieval service.

### 7.2 Material gaps and defects

| Requirement | Inspected finding |
|---|---|
| Operation/query authority classification | Not implemented in the inspected retrieval class |
| Lock 11 hard-fail/restricted-response routing | Not implemented in the inspected retrieval class |
| Source/surface allow/deny evaluation | Not implemented in the inspected retrieval class |
| Authority-class filtering before ranking | Not implemented |
| Approved-corpus membership check | Not implemented in the selector |
| Schema/identity verification before injection | Not implemented in the selector/store read path |
| Quarantine/exclusion/supersession filtering | Not implemented |
| Request type/capability-aware eligibility | Not implemented; validated-plan selection uses objective keyword overlap |
| Stable deterministic tie-break | Partially present for selected artifact classes via ID |
| Stable filesystem read ordering | Not guaranteed; store uses unsorted `Path.glob` results |
| Failure/correction relevance policy | Not implemented; ID order is used |
| Retrieval-set manifest and ID | Not implemented |
| Corpus manifest and integrity audit | Not demonstrated |
| Selected source IDs retained after compaction | Not preserved in compact example payloads |
| Full source/version provenance | Not preserved by compact examples |
| Failure-to-correction lineage in retrieved context | Not preserved by current compaction |
| Retrieval parameters bound into determinism envelope | Not demonstrated |
| Retrieval failure artifact | Not implemented in the inspected planning retrieval class |
| Retrieval-specific test suite | No planning retrieval test suite was found in the inspected `src/peis/tests` tree |

Additional defects documented by the planning lifecycle:
- failure pipeline discards the failure ID returned by the store;
- recovery can therefore persist a correction with `original_failure_id: null`;
- correction compaction reads `validation_result.plan`, while the persisted correction shape stores `corrected_output`;
- failure compaction uses `normalized_output` as `raw_output`, losing the actual raw output when both exist;
- no versioned retrieval-set manifest identifies selected IDs, order, ranking policy, and parameters.

### 7.3 Authority boundary is documented, not fully enforced in code

The current retrieval class returns examples as plain dictionaries. It does not itself attach or enforce the complete authority labels, source provenance, and current-session bindings needed to ensure downstream prompt assembly treats each item correctly.

The prompt builder's static instructions do not replace machine-enforced eligibility and provenance checks. A prompt warning cannot enforce a security or governance boundary.

### 7.4 Accurate implementation conclusion

PEIS has a functioning first-pass planning retrieval selector and detailed retrieval governance documentation. It does not yet demonstrate the full lifecycle of authority-aware source routing, eligible-corpus filtering, integrity verification, provenance-preserving compaction, retrieval-set manifests, or Lock 11 failure behavior.

## 8. Recommended implementation sequence

1. Define/resolve the operation classification and source/surface authority requirements at the routing boundary.
2. Implement Lock 11 routing outcomes before retrieval: HARD_FAIL with persisted failure artifact, or explicitly restricted supporting response.
3. Resolve the current session's canonical schema, policy, capability snapshot, prompt pack, and corpus manifest; fail if required references are missing or invalid.
4. Define source/artifact eligibility rules for each operation class and artifact type.
5. Verify artifact schema, deterministic ID, content hash, source version, status, and lineage before ranking.
6. Filter ineligible, quarantined, superseded, or out-of-corpus records before ranking.
7. Implement request-class and capability-aware typed selection.
8. Define deterministic ranking, parameters, and stable tie-breaking.
9. Generate a versioned RetrievalSet manifest with selected artifact IDs, content hashes, exact order, provenance, ranking policy, and parameters.
10. Bind the retrieval-set ID and applicable retrieval parameters into the planning session/determinism context.
11. Preserve source IDs, artifact classes, validation outcomes, and failure/correction lineage through compaction.
12. Correct the failure-ID hand-off and correction/failure compaction field mismatches.
13. Add tests for every Lock 11 branch, disallowed sources, missing sources, corrupt records, authority leakage, deterministic ordering, changed retrieval-set identity, provenance preservation, and retrieval replay.

## 9. Decision and status register

| Requirement | Historical status | Inspected implementation status |
|---|---|---|
| Retrieval does not create authority | Binding doctrine | Not fully enforced in retrieval code |
| Canonical inputs separate from instructional examples | Documented architecture | Not fully represented/enforced by selector |
| Current session schema/policy/capabilities govern | Binding planning invariant | Snapshot binding incomplete elsewhere; selector does not enforce |
| Lock 11 authoritative-flow hard fail | Finalized and binding | Not implemented in inspected planning retrieval class |
| Lock 11 restricted supporting response | Finalized and binding | Not implemented in inspected planning retrieval class |
| No silent fallback/scope expansion | Finalized and binding | No routing enforcement demonstrated |
| Exact/type-based retrieval over semantic sprawl | Historical retrieval principle | Current selector uses basic keyword overlap |
| Eligibility before ranking | Lifecycle requirement | Not implemented |
| Deterministic selection and tie-breaking | Binding retrieval requirement | Partial stable-ID sorting; filesystem order and policy incomplete |
| Retrieval-set ID/manifest | Required when retrieval affects output | Not implemented |
| Corpus manifest/integrity audit | Lifecycle requirement | Not demonstrated |
| Source IDs and provenance retained in prompt context | Lifecycle requirement | Current compaction strips them |
| Failure/correction lineage | Lifecycle requirement | Current hand-off/compaction defects |
| Lock 16 retrieval context binding | Finalized and binding | Not demonstrated end-to-end |
| Retrieval failure artifact | Lock 11 requirement | Not implemented in inspected planning retrieval path |
| Retrieval replay tests | Required verification | Not found in inspected tests |

## 10. Final assessment

The PEIS retrieval architecture is explicit about authority: canonical contracts govern, examples inform, and retrieval cannot promote or authorize anything. Lock 11 is also unambiguous: authoritative operations hard-fail when required retrieval is disallowed or unavailable; supporting operations may proceed only under an explicitly declared restriction.

The implementation has not caught up with that architecture. The current selector's keyword overlap and stable-ID ordering are useful beginnings, but they do not amount to authority-aware retrieval, a versioned deterministic retrieval set, or enforced Lock 11 behavior.

**The primary implementation risk is authority leakage through context:** an instructional or lower-authority retrieved item could be passed downstream without sufficient machine-enforced class, provenance, eligibility, and current-session checks. Prompt wording alone is not an adequate control.

No implementation changes or tests were run for this document. The findings are based on static inspection of the repository files listed above.

---

**End of Retrieval Determinism and Authority Enforcement Assessment.**
