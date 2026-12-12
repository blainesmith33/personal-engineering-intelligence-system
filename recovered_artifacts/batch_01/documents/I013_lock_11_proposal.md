It came from the earlier numbered lock sequence. We do not need that shorthand.

Proceeding directly.

---

# 🔒 LOCK 11 — RETRIEVAL FAILURE BEHAVIOR (PROPOSED FOR FINALIZATION)

**STATUS:** Proposed Lock  
**SCOPE:** Query Routing, Retrieval Layer, Authority Enforcement, Failure Handling

---

## 1. Core Question

When a query requires a retrieval surface, source, or authority class that is **not allowed**, what must the system do?

This must be deterministic. No silent fallback, no implicit broadening, no “best effort” behavior without policy.

---

## 2. Recommended Lock

The correct rule is:

### **Authoritative flows hard-fail. Supporting/exploratory flows may return restricted results.**

That yields a two-path doctrine:

---

## 3. Flow Classes

### A. **Authoritative / Decision-Bearing Flows**
These include any flow whose output could affect:

- identity
- policy
- promotion
- canonical registry state
- authoritative internal decisions
- evidence-bound decision artifacts
- conflict resolution
- stop-state transitions

For these flows:

## Rule
If required retrieval surfaces/sources are disallowed or unavailable:

### → **HARD FAIL**
The system must:
- stop the retrieval attempt
- emit a routing/retrieval failure artifact
- mark the result as unresolved or blocked
- require escalation or human intervention if continuation is needed

### Prohibitions
It must **not**:
- substitute lower-authority sources
- answer from partial supporting evidence
- infer around the gap
- silently degrade

---

### B. **Supporting / Exploratory / Non-Authoritative Flows**
These include flows whose outputs are informational only, such as:

- exploratory retrieval
- recommendation support
- writer support
- contextual assistance
- non-binding technical lookup
- non-authoritative RAG answers

For these flows:

## Rule
If some required retrieval surfaces/sources are disallowed or unavailable:

### → **RESTRICTED RESPONSE ALLOWED**
The system may:
- use only allowed sources
- return a partial or scoped answer
- explicitly declare that disallowed/unavailable surfaces were excluded
- mark the response as non-authoritative / incomplete where applicable

### Requirements
It must:
- identify that scope restriction occurred
- not imply full coverage
- not present the answer as authoritative completeness

---

## 4. Canonical Decision Rule

The system must classify the query/operation first.

### If operation class is:
- **IDENTITY**
- **POLICY**
- **CONTINUITY** where authoritative continuity is required
- **DIAGNOSTIC** when tied to decision artifacts
- **OPTIMIZATION** when producing decision-bearing outputs

and disallowed required sources exist:

### → Hard fail

### If operation class is:
- **RETRIEVAL**
- **RECOMMENDATION**
- **EXPLORATORY**
- writer-supporting technical lookup
- non-binding contextual assistance

and disallowed required sources exist:

### → Restricted response permitted

---

## 5. Failure Artifact Requirement

For any hard-fail retrieval routing event, the system must emit a persisted artifact.

Minimum required fields:

```json
{
  "retrieval_failure_id": "rf_<deterministic_id>",
  "query_analysis_id": "qa_<id>",
  "operation_class": "string",
  "requested_surfaces": [],
  "allowed_surfaces": [],
  "disallowed_surfaces": [],
  "failure_reason": "DISALLOWED_SOURCE | DISALLOWED_SURFACE | INSUFFICIENT_AUTHORITY | UNAVAILABLE_REQUIRED_SURFACE",
  "result_status": "HARD_FAIL",
  "policy_snapshot_id": "pol_<id>",
  "occurred_at_utc": "timestamp"
}
```

This can be refined later, but the doctrinal requirement is that hard-fail routing violations must be explicit and auditable.

---

## 6. Restricted Response Semantics

When restricted response is allowed, the system must attach an explicit insufficiency state.

Minimum semantics:

- `scope_restricted = true`
- `authoritative_complete = false`
- `restriction_reason = ...`

The output must never be phrased or stored as though it had complete eligible access.

---

## 7. Determinism Rule

Given identical:

- query analysis
- authority requirement
- policy snapshot
- surface availability
- source eligibility

the system must produce the same outcome:

- same hard fail
- or same restricted response classification

No runtime discretion.

---

## 8. Hard Prohibitions

The system must never:

- silently broaden retrieval scope
- silently downgrade authority requirement
- use disallowed surfaces “just for context”
- replace authoritative retrieval needs with heuristic or writer output
- present restricted answers as complete answers

---

## 9. Relationship to Existing Locks

This lock is consistent with prior doctrine:

- retrieval never defines identity
- authority determines allowed sources
- no silent guessing
- generated/inferred content cannot bypass validation
- evidence/decision artifacts require strict binding

---

## 10. Final Recommended Lock Text

### **LOCKED RULE**
If a required retrieval surface or source is disallowed:

- **Authoritative or decision-bearing flows** must hard-fail and emit a retrieval failure artifact.
- **Supporting or exploratory flows** may return a restricted response using only allowed sources, but must explicitly declare the restriction and incompleteness.

---

## 11. Why this is the right rule

A pure global hard-fail rule would be too rigid for exploratory use.
A pure partial-answer rule would be unsafe for authoritative use.

This split preserves:
- correctness
- governance
- usability
- auditability

---

If you want, I will now convert this from proposed wording into the next **FINAL lock artifact** and then move to the next ambiguity after that.