Understood. We will finish **all remaining hardening and lock work in this chat**, with no implementation drift and no unresolved ambiguity.

Current authoritative lock state includes the identity boundary, VALIDATED artifact, and evidence binding structure. fileciteturn3file0

The next lock should be:

# 🔒 NEXT LOCK CANDIDATE — RETRIEVAL FAILURE BEHAVIOR

This is the next dependency because you already locked:
- hard routing enforcement
- retrieval non-authority
- authority-gated surfaces

What is still ambiguous is:

## Question
When a query requires a **disallowed retrieval surface or source**, what must the system do?

### Candidate outcomes
**A. Hard fail + emit routing failure artifact + require escalation**  
System does not answer from partial sources.

**B. Restricted answer from allowed sources only + explicit insufficiency state**  
System may answer, but only within allowed scope and must declare incompleteness.

**C. Auto-escalate before execution**  
System pauses and requires approval or human direction before continuing.

This needs a formal lock because it affects:
- safety
- authority compliance
- user-facing behavior
- determinism of failure handling

My recommendation, based on the doctrine so far, is:

**B for exploratory/supporting flows, A for identity/policy/authoritative flows.**

That would preserve strictness where correctness matters most, without making the system unusably brittle in lower-authority contexts.

If you want strict one-step progression, reply with:

`4`

and I will draft the formal lock for Retrieval Failure Behavior.