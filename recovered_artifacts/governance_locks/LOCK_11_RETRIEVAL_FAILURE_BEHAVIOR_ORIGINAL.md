<!-- Historical source: extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md, lines 1611-1790. Preserved as originally recorded. -->

# 🔒 LOCK 11 — RETRIEVAL FAILURE BEHAVIOR (FINAL)

**STATUS:** LOCKED  
**SCOPE:** Query Routing, Retrieval Layer, Authority Enforcement, Failure Handling

---

## 🧭 CORE RULE

If a required retrieval surface or source is disallowed or unavailable:

- **Authoritative / decision-bearing flows → HARD FAIL**
- **Supporting / exploratory flows → RESTRICTED RESPONSE (explicitly declared)**

No silent fallback. No implicit scope expansion.

---

## 🧱 FLOW CLASSIFICATION (BINDING)

### A. Authoritative / Decision-Bearing Flows

Includes any operation that can affect:

- Identity (GA0)
- Policy (GA1)
- Internal authoritative decisions (GA2)
- Promotion eligibility or execution
- Registry state
- Evidence-bound decision artifacts
- Conflict resolution
- Stop-state transitions

### Behavior

→ **HARD FAIL (MANDATORY)**

System must:
- stop execution
- emit retrieval failure artifact
- mark result as unresolved / blocked
- require escalation for continuation

### Prohibited

- partial answers from allowed sources  
- substitution with lower-authority data  
- inference around missing data  
- silent degradation  

---

### B. Supporting / Exploratory / Non-Authoritative Flows

Includes:

- Retrieval (informational)
- Recommendation
- Exploratory queries
- Writer support
- Non-binding technical lookup

### Behavior

→ **RESTRICTED RESPONSE ALLOWED**

System may:
- use only allowed sources
- return partial/scoped answer

### Required

System must:
- declare restriction explicitly
- mark result as incomplete
- not imply full coverage
- not elevate authority

---

## 📊 CANONICAL DECISION RULE

Based on `QueryAnalysisObject.primary_intent`:

### Hard Fail Required
- IDENTITY  
- POLICY  
- CONTINUITY (authoritative)  
- DIAGNOSTIC (decision-bound)  
- OPTIMIZATION (decision output)

### Restricted Response Allowed
- RETRIEVAL  
- RECOMMENDATION  
- EXPLORATORY  
- Writer-support contexts  

---

## 📦 FAILURE ARTIFACT (MANDATORY FOR HARD FAIL)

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

---

## 🧾 RESTRICTED RESPONSE SEMANTICS

When allowed:

- `scope_restricted = true`
- `authoritative_complete = false`
- `restriction_reason = <explicit>`

---

## 🔁 DETERMINISM RULE

Given identical:

- query analysis  
- authority requirement  
- policy snapshot  
- allowed/disallowed surfaces  
- system state  

→ outcome must be identical:
- same HARD FAIL  
- or same restricted response classification  

---

## 🚫 HARD PROHIBITIONS

The system must never:

- broaden retrieval scope silently  
- downgrade authority requirement implicitly  
- use disallowed sources “for context”  
- substitute authoritative need with inference  
- present restricted results as complete  

---

## 🔗 DOCTRINAL ALIGNMENT

This lock enforces:

- Authority > Retrieval  
- No silent guessing  
- No inference bypass  
- Strict separation of authoritative vs supporting data  

---

## 🧠 FINAL DOCTRINE

Authoritative flows require complete, allowed evidence access.  
If that access is not permitted, the system must stop.  

Exploratory flows may proceed under restriction,  
but must explicitly declare their limits.

---

## ✅ STATUS

**LOCK 11 — FINALIZED AND BINDING**
