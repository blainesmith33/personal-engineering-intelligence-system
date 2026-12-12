# PEIS — Relationship Persistence and Lifecycle Policy

**Document class:** Historical decision recovery, implementation assessment, and unresolved policy specification  
**Version:** 1.0  
**Status:** Relationship model recovered; persistence policy not finalized; implementation absent from inspected repository  
**Scope:** Typed relationships between PEIS objects, evidence binding, authority classification, persistence, retrieval, promotion, correction, supersession, and lifecycle governance  
**Related documents:**
- `docs/FORMAL_GOVERNANCE_LOCK_REGISTER.md`
- `docs/PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md`
- `docs/PLANNING_ARTIFACT_PERSISTENCE_AND_RETRIEVAL_LIFECYCLE.md`
- `docs/CAPABILITY_INVENTORY_AND_SESSION_SNAPSHOT_GOVERNANCE.md`
- `docs/DETERMINISTIC_EXECUTION_AND_VALIDATION_CONTRACT.md`
- `docs/UNIVERSAL_DESIGN_DOCUMENT_v1.1.md`
**Primary historical sources:**
- `extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md`
- `extracted_chats/PEIS Planning Review_69ce7d11-082c-83e8-9523-b2bf00c68cb2.md`
- `extracted_chats/PEIS - IMP_69c96f01-a78c-83e8-8dc6-56418406f6f4.md`

---

## 1. Purpose and recovery status

The original PEIS Project Index defines a typed relationship model and records its authority rules. The same Project Index separately identifies relationship persistence policy as an outstanding hard-lock requirement.

This distinction is binding on this recovery effort:

- The relationship types and basic source-authority rules below are recovered historical decisions.
- The lifecycle and persistence questions that were left open are not silently resolved here.
- Proposed implementation requirements are clearly identified as recommendations, not historical locks.
- This document does not create a new numbered governance lock or claim that Lock 6's full original text has been recovered.

The Formal Governance Lock Register records Lock 6 as **Relationship Object Creation Authority**, referenced as locked but with its full original artifact unavailable in the recovered exports. The Project Index's Relationship Model section is marked locked and attributes its creation-authority ambiguity to Lock 6.

## 2. Recovered relationship model

### 2.1 Relationship types

The Project Index records the following relationship types:

| Type | Meaning |
|---|---|
| `DERIVES_FROM` | One object derives from another |
| `IMPLEMENTS` | One object implements another |
| `DEPENDS_ON` | One object depends on another |
| `PRODUCES` | One object produces another |
| `CONSUMES` | One object consumes another |
| `RELATES_TO` | General relationship between objects |
| `CONFLICTS_WITH` | One object conflicts with another |
| `SUPPORTS` | One object supports a claim or object |
| `EXPLAINS` | One object explains another |
| `CAUSED_BY` | One object or event was caused by another |
| `RESOLVES` | One object resolves another |
| `VERSION_OF` | One object is a version of another |

The repository's recovered source does not establish additional relationship types as part of this locked list. Adding types requires an explicit schema/version change and governance review.

### 2.2 Core invariant

The Project Index states:

> Relationships are claims → require evidence.

A relationship is therefore not merely a convenient graph edge or an inferred database join. It is a structured claim that two identified objects stand in a particular relation.

A relationship must not be treated as verified merely because:
- a writer generated it;
- a model inferred it;
- two objects co-occur in a document;
- a retrieval system returned both objects;
- the relationship was stored in a database or graph index;
- another relationship points to it.

### 2.3 Historical source-authority rules

The Project Index records:

| Origin | Historical authority class |
|---|---|
| Knowledge-processing Pipeline | GA5 |
| Writer | GA6 |
| Promoted relationship | GA0, only after promotion |

It explicitly states that GA0 relationships require promotion.

These are recovered rules. The full Lock 6 text is not available in the current exported corpus, so any additional Lock 6 conditions must be recovered rather than inferred.

## 3. Relationship creation authority

The Project Index's earlier ambiguity section asks who may create relationships and lists three possibilities: pipeline only, writer allowed at GA6, and promotion required before persistence.

The later locked Relationship Model supplies the recovered answer for origin classification:

- Pipeline-created relationship claims are GA5.
- Writer-created relationship claims are GA6.
- GA0 requires promotion.

This resolves the origin classification visible in the recovered Project Index. It does **not** fully settle whether every non-GA0 relationship may be durably stored, how long it may be retained, or what controls are required before it is eligible for retrieval.

Creation, persistence, retrieval eligibility, and authority promotion are separate operations. They must not be collapsed into one event.

## 4. Relationship persistence is not finalized

The Project Index explicitly lists **Relationship persistence policy** among the items still requiring hard locks.

It records this specific unresolved question:

> Are all persisted relationships required to be promoted, or can GA5 links persist long-term?

The options recorded in the historical discussion were:

- **A.** Only GA0 relationships are persisted long-term.
- **B.** GA5/GA6 may persist but are explicitly non-authoritative.
- **C.** A mixed policy with expiration rules.

The available recovered text does not show a final selection among these options.

Therefore this document does not declare A, B, or C to be the adopted policy. In particular, it does not claim that GA5/GA6 records may persist indefinitely, nor that only GA0 relationships may be stored.

## 5. Lifecycle stages that must remain distinct

The following is a proposed lifecycle decomposition to make the outstanding policy implementable. It is not a claim that every stage name or transition was historically locked.

1. **Creation:** An authorized pipeline or writer emits a candidate relationship claim.
2. **Structural validation:** The relationship type, endpoints, source, and required fields are checked.
3. **Evidence binding:** The claim is bound to its supporting evidence and relevant provenance.
4. **Authority classification:** The claim receives the correct source-derived authority class (historically GA5 or GA6 at creation).
5. **Persistence decision:** The system applies the still-to-be-finalized policy governing whether this class may be durably stored.
6. **Eligibility decision:** The record is evaluated for a particular use, such as display, retrieval, explanation, or promotion review.
7. **Promotion:** A separate governed process may promote a relationship to GA0 only when all applicable promotion requirements succeed.
8. **Correction or supersession:** A later claim may correct or supersede an earlier claim without silently rewriting the original record.
9. **Archival or deletion:** Lifecycle disposition follows a separately approved retention and deletion policy.

No stage may silently confer the authority of a later stage.

## 6. Evidence and provenance requirements

The recovered core rule requires evidence for relationship claims. The exact relationship-specific evidence schema was not located in the available source exports.

The following are recommended minimum requirements for a future versioned schema, subject to reconciliation with Lock 10 and the canonical evidence contracts:

- stable relationship artifact ID;
- schema version and relationship type;
- source object ID and target object ID;
- directionality semantics for the selected relationship type;
- creator/origin classification (pipeline or writer);
- source artifact or extraction provenance;
- one primary evidence snapshot and any explicitly ordered supplemental snapshots, following the applicable evidence-binding contract;
- evidence locator(s) sufficient to identify the supporting material;
- validation result and validator identity;
- authority binding;
- creation metadata that is excluded from deterministic identity where the canonical identity contract requires it;
- links to any correction, supersession, or promotion artifacts.

A relationship must not be promoted merely because it has an evidence snapshot ID. The referenced evidence must resolve, be valid for the claim, and satisfy the applicable promotion and conflict checks.

The existing Lock 10 evidence-binding rule requires one primary evidence snapshot and zero or more ordered supplemental snapshots for evidence-bound artifacts. A relationship schema must reuse that canonical structure rather than inventing a competing evidence-binding format.

## 7. Authority and promotion boundary

### 7.1 GA5 and GA6 are not GA0

The recovered Project Index makes the origin distinction explicit:
- Pipeline output: GA5.
- Writer output: GA6.
- GA0: promotion required.

A relationship must never become authoritative solely because it has been persisted, indexed, retrieved, repeated, or used as an example.

### 7.2 Promotion must remain a separate governed transition

The Project Index describes the global promotion path as:

`GA7 → GA6 → VALIDATED → GA0/GA1/GA2`

The Formal Governance Lock Register records Lock 8's strict identity authority boundary and Lock 9's requirement for a persisted validated transition artifact before authority promotion.

The precise applicability of every global promotion stage to relationship objects must be checked against the full canonical promotion contract when recovered. This document does not invent a relationship-specific shortcut.

### 7.3 Current code vocabulary is not automatically the historical GA mapping

The current `src/peis/core/authority.py` defines `authoritative`, `derived_authoritative`, `advisory`, and `descriptive` classes, with evidence and policy binding requirements for authoritative classes.

The inspected source does not define a complete explicit mapping between those current enum values and historical GA0/GA5/GA6 classes for relationship records. That mapping must be documented and validated before implementing a relationship store. Do not assume that a similarly named or conceptually related enum is an exact GA-class substitute.

## 8. Correction, conflict, and supersession

The historical sources establish that relationships are evidence-backed claims and that promotion is governed. They do not provide a complete finalized relationship-specific correction or supersession policy.

Recommended implementation constraints, pending formal approval:

- Never edit a persisted relationship in place to change its endpoints, type, evidence, or authority.
- Represent a correction as a new artifact linked to the prior relationship and the evidence explaining the correction.
- Preserve the original record and its original authority classification.
- Represent supersession explicitly; do not infer it from timestamps or the presence of a newer record.
- Distinguish a factual contradiction from a stale version, a duplicate claim, and a resolved conflict.
- Do not automatically promote the correcting relationship.
- Require the applicable conflict-resolution and promotion processes before any authority-bearing change.
- Ensure all lineage references resolve to artifacts of the expected type.

The exact correction artifact type, conflict statuses, supersession semantics, and whether a superseded relationship remains eligible for historical retrieval are open schema/governance decisions.

## 9. Retention, expiration, and deletion

The historical Project Index explicitly leaves long-term persistence unresolved. It records expiration rules only as one possible option, not as an adopted policy.

The following questions remain open:

1. May GA5 pipeline relationships be persisted? If so, under what retention conditions?
2. May GA6 writer relationships be persisted? If so, under what retention conditions?
3. Are GA5 and GA6 records eligible for retrieval, display, or explanation before promotion?
4. Do any non-authoritative relationship classes expire automatically?
5. What event or authority may archive or delete a relationship?
6. Does deletion require a tombstone or retained audit reference?
7. How are relationships affected when an endpoint is superseded, quarantined, or deleted?
8. How are stale evidence references handled?
9. Can a relationship be reinstated after a correction or conflict resolution?
10. What retention rules apply to the evidence supporting a relationship?

No retention period, TTL, deletion authority, or automatic-expiration rule is finalized by this document.

## 10. Retrieval and graph-use constraints

The relationship model is intended to provide typed links among PEIS objects. Retrieval must preserve the relationship's class, provenance, and authority.

Recommended constraints:
- Retrieval may return a relationship only when its record and required endpoints/evidence resolve.
- Results must preserve relationship type, direction, source authority, and evidence provenance.
- GA5/GA6 relationships must not be presented as GA0 facts.
- A retrieved relationship cannot create a new authority path or expand a capability surface.
- Conflicting or superseded claims must remain distinguishable.
- Graph traversal must not silently traverse quarantined, invalid, or ineligible claims.
- Retrieval-set identity and ranking inputs must be deterministic wherever relationship retrieval can affect model output.
- Missing required relationship records or evidence must follow the applicable retrieval-failure behavior; do not substitute a plausible edge.

These are recommended implementation safeguards consistent with the recovered authority and evidence boundaries. The exact graph query, ranking, and traversal policy remains to be specified.

## 11. Current repository implementation assessment

This assessment is based on the current default-branch tree and source files inspected during this recovery. It is not a claim that tests were run.

### 11.1 Present foundations

| Component | Current source | Finding |
|---|---|---|
| Authority classes and bindings | `src/peis/core/authority.py` | Present; defines current authority vocabulary and decision-authority guards |
| Evidence binding primitives | `src/peis/core/evidence.py` | Present; immutable evidence/policy references and binding consistency checks |
| Validation primitives | `src/peis/core/validation.py` | Present; generic structural validation helpers |
| Authority tests | `src/peis/tests/test_core_authority.py` | Present; basic authoritative/advisory decision checks |
| Evidence tests | `src/peis/tests/test_core_evidence.py` | Present; basic binding equality/mismatch checks |
| Historical relationship type list | Project Index | Present as documented historical design |
| Historical source-authority rules | Project Index | Present as documented historical design |

### 11.2 Missing implementation

The current source tree contains no relationship-specific implementation or schema. In particular, the inspected tree does not contain:
- a relationship object model or typed relationship enum;
- a relationship schema or JSON Schema;
- a relationship repository/store;
- relationship identity and deterministic hashing;
- relationship evidence validation;
- endpoint existence/type validation;
- source-origin classification enforcement for GA5 versus GA6;
- relationship promotion integration;
- correction/supersession lineage;
- relationship-specific retrieval or graph traversal;
- relationship lifecycle tests.

The Project Index contains historical implementation planning references to `relationships.py`, but the current repository tree does not contain that file. The historical implementation conversation also records a decision to delete `relationships.py` at that stage because it was too ambiguous and domain modeling was considered premature before base invariants were locked. That historical removal must not be mistaken for a completed relationship subsystem.

### 11.3 Accurate status

The relationship model is documented historically, and general authority/evidence primitives exist in code. The relationship-specific schema, persistence policy, and implementation are not present in the inspected repository.

The accurate conclusion is:

> PEIS has a recovered relationship taxonomy and source-authority model, plus foundational authority and evidence primitives. It does not yet have a finalized relationship persistence policy or an implemented relationship lifecycle.

## 12. Recommended implementation sequence

Do not begin by writing `relationships.py`. Resolve the governance and schema dependencies first.

1. Recover the full original Lock 6 text, if available, and reconcile it with the Project Index's locked Relationship Model section.
2. Explicitly decide the unresolved persistence question: GA0-only, durable non-authoritative GA5/GA6, or a mixed/expiring model.
3. Define allowed uses for each persisted authority class: display, explanation, retrieval, graph traversal, decision input, and promotion review.
4. Define relationship-specific evidence requirements consistent with Lock 10.
5. Define endpoint identity/type validation and relationship directionality.
6. Define deterministic identity, immutable writes, collision handling, and read verification consistent with the artifact lifecycle contracts.
7. Define correction, conflict, supersession, archival, deletion, and retention semantics.
8. Define the mapping between historical GA classes and the current authority-binding vocabulary, or retain explicit GA class fields if that is the canonical architecture.
9. Produce a versioned Relationship schema and lifecycle contract.
10. Implement the relationship object and persistence layer only after the preceding decisions are approved.
11. Implement promotion integration without bypassing Locks 8 and 9.
12. Implement typed retrieval/graph traversal with provenance and eligibility filtering.
13. Add tests for evidence requirements, invalid endpoints, authority leakage, immutable identity, collisions, correction lineage, supersession, retention behavior, and deterministic retrieval.

## 13. Decisions requiring explicit approval

The following decisions are not finalized in the recovered historical record:

| Decision | Historical status |
|---|---|
| Relationship type taxonomy | Locked in Project Index |
| Relationship claims require evidence | Locked in Project Index |
| Pipeline-created relationships originate as GA5 | Locked in Project Index |
| Writer-created relationships originate as GA6 | Locked in Project Index |
| GA0 relationships require promotion | Locked in Project Index |
| Whether GA5/GA6 relationships may persist long-term | Open |
| Whether only GA0 relationships persist long-term | Open |
| Whether non-authoritative relationships expire | Open |
| Retrieval/display permissions for persisted GA5/GA6 relationships | Open |
| Relationship-specific evidence schema | Not recovered/finalized |
| Correction and supersession contract | Not recovered/finalized |
| Retention, archival, deletion, and tombstone policy | Open |
| Exact GA-to-current-authority-enum mapping | Not demonstrated |
| Relationship schema, store, and tests | Not implemented in inspected tree |

These open items should be resolved explicitly with the user and recorded in the governance register before implementation. No option in this table is silently selected by this recovery document.

---

**End of Relationship Persistence and Lifecycle Policy.**
