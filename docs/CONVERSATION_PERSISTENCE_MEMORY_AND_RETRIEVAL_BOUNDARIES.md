# PEIS — Conversation Persistence, Memory, and Retrieval Boundaries

**Document class:** Recovered architecture contract and gap assessment  
**Version:** 1.0  
**Status:** Historical requirements consolidated; relationship-persistence policy and general conversation-retention decisions remain unresolved  
**Scope:** Frontend conversation history, transient multi-agent exchanges, PEIS planning artifacts, retrieval memory, and the authority boundary between them  
**Related documents:**
- `docs/PLANNING_ARTIFACT_PERSISTENCE_AND_RETRIEVAL_LIFECYCLE.md`
- `docs/PROMPT_PACK_GROUNDING_CORPUS_AND_CURATED_LEARNING_LIFECYCLE.md`
- `docs/MULTI_AGENT_OPERATING_AND_CONFLICT_RESOLUTION_CONTRACT.md`
- `docs/GATEWAY_API_AND_MULTI_AGENT_INTERACTION_CONTRACT.md`
- `docs/PLANNING_ARTIFACT_SCHEMA_SPECIFICATIONS.md`
- `docs/FORMAL_GOVERNANCE_LOCK_REGISTER.md`
**Primary historical sources:**
- `extracted_chats/PEIS Environment Design_69c9e242-3c84-83e8-892b-6d71f5fdb7b9.md`
- `extracted_chats/PEIS Conversation Layer_69ceb26c-5fdc-83e8-b08a-9496fef66981.md`
- `extracted_chats/PEIS - Project Index_69c96513-b4d8-83e8-9f09-58676374c3e6.md`
- `extracted_chats/PEIS Planning Review_69ce7d11-082c-83e8-9523-b2bf00c68cb2.md`

---

## 1. Purpose

This document closes a documentation gap between the existing planning-artifact persistence lifecycle and the broader conversation environment.

The historical design distinguishes a shared human-facing conversation from the durable PEIS planning environment. It also explicitly warns that conversational state, prompt injection, and retrieval context are not substitutes for persistent machine-readable contracts.

The purpose here is to define the boundaries between four different information domains:

1. Frontend conversation history.
2. Ephemeral multi-agent exchange and runtime state.
3. PEIS authoritative and governed artifacts.
4. Retrieval memory and instructional examples derived from eligible artifacts.

This document consolidates recovered requirements and records implementation gaps. It does **not** claim that the unresolved relationship-persistence policy has been finalized, and it does not silently create a new numbered governance lock.

## 2. Historical design decisions recovered

### 2.1 The conversation is an interface, not the planning system

The PEIS Environment Design conversation explicitly rejects a prompt-centric design whose correctness depends on what a model remembers in a particular chat.

The durable unit is a persistent planning runtime with versioned artifacts and fixed contracts—not a successful conversation.

A fresh session must be able to reconstruct its PEIS planning context even when chat history is empty. Open WebUI (or another frontend) is a client of the planning control plane, not the authority or sole persistence mechanism for planning state.

### 2.2 Three persistence levels

The historical design defines three distinct persistence concerns:

- **Operational persistence:** reconstruct the planning environment and its bound state across process restarts and sessions.
- **Behavioral persistence:** preserve versioned prompts, role contracts, schemas, policies, capability definitions, and orchestration rules.
- **Learning persistence:** preserve validated plans, failure cases, correction cases, and curated example sets for future grounded drafting.

These are already specified in detail in `PLANNING_ARTIFACT_PERSISTENCE_AND_RETRIEVAL_LIFECYCLE.md`. This document references rather than duplicates that lifecycle.

### 2.3 Conversation history is not PEIS memory

The Environment Design explicitly excludes broad chat history and raw retrieved passages from the PlanningSessionSnapshot. It also states that PEIS should remain grounded when chat history is empty.

The multi-agent contract classifies ordinary conversational exchanges, intermediate suggestions, and raw reasoning traces as ephemeral rather than authoritative PEIS artifacts. It permits preserving raw model output when required as evidence inside a defined failure or audit artifact.

Therefore:
- a chat transcript is not automatically a planning artifact;
- a model message is not authoritative because it appears in conversation history;
- chat history must not be injected wholesale as planning context;
- durable PEIS memory is reconstructed from governed artifacts and bound control context.

### 2.4 Relationship persistence remains unresolved

The historical Project Index explicitly lists **Relationship persistence policy** among the items still requiring a hard lock.

The available extracted record does not provide a complete finalized relationship-persistence contract. This document therefore does not invent one. Relationship objects, identity links, relationship evidence, and promotion authority remain governed by their own applicable schemas and locks; their retention, versioning, supersession, and deletion semantics require a separate decision based on recovered source material.

## 3. Four information domains and their authority

| Domain | Examples | Persistence role | Authority |
|---|---|---|---|
| Frontend conversation history | User messages, assistant replies, visible agent turns | Conversation continuity, user review, interface history | No independent PEIS authority |
| Ephemeral orchestration state | In-flight messages, intermediate drafts, turn counters, provider responses | Exists for the active run; may be retained only under an explicit diagnostic/audit policy | Untrusted runtime material |
| Governed PEIS artifacts | Session snapshots, validated plans, failure/correction records, decisions, evidence and execution records | Durable, typed, versioned, lineage-preserving state | Determined by artifact type, authority class, validation, and applicable locks |
| Retrieval memory | Curated validated examples, failure/correction examples, retrieval-set manifests | Supplies bounded context to later evaluations | Instructional only unless a separate authority-promotion process applies |

A storage location does not confer authority. A message saved in a database, chat export, log, or vector index remains in its original information class unless it passes the applicable governed promotion process.

## 4. Required boundaries

### 4.1 Frontend conversation history

The frontend may maintain a user's visible conversation history and present messages from the user, Local AI, ChatGPT, and PEIS.

The frontend's history is useful for continuity and inspection, but:
- it is not the canonical store for PEIS plans, policies, evidence, capability snapshots, or decisions;
- its retention or deletion must not silently alter immutable PEIS artifacts;
- PEIS must not assume a frontend thread is available when reconstructing a planning session;
- a frontend transcript must not be treated as a trusted source merely because it is associated with a known user or thread.

The precise frontend retention and export behavior is outside the PEIS artifact-store contract and must be documented against the selected frontend.

### 4.2 Ephemeral multi-agent exchange

Intermediate Local AI and ChatGPT messages are conversation traffic unless a defined artifact contract requires preserving a particular output as evidence.

Ephemeral exchange may be passed to subsequent agent turns within the same active run. It must not silently become cross-session memory or an authoritative artifact.

If an exchange is retained for diagnostics, audit, or replay, the record must identify its class, source, run/session association, and intended use. It must remain non-authoritative and must not be injected into planning retrieval as if it were a validated example.

The exact retention duration, diagnostic payload, and opt-in/operational policy for these records remain open decisions.

### 4.3 Governed PEIS artifacts

Planning artifacts and control artifacts are governed by their existing schemas and lifecycle contract.

Examples include:
- PlanningSessionSnapshot and its referenced immutable inputs;
- capability and policy snapshots;
- prompt-pack and grounding-corpus manifests;
- validated plans;
- planning failure and correction cases;
- conflict and HALT records when their schemas and persistence are implemented;
- evidence-bound decisions and execution-result records.

A record becomes eligible for a particular use only after the required schema, identity, provenance, lineage, validation, and authority checks for that artifact type succeed.

An artifact's persistence does not itself authorize execution, promote identity or policy, or make it eligible for every retrieval set.

### 4.4 Retrieval memory

Retrieval is a context-construction service, not a general-purpose memory dump.

It may select:
- current canonical schemas, policy, and capability context through the session-bound control path;
- validated plans as positive instructional examples;
- failure cases as negative instructional examples;
- correction cases as linked instructional examples;
- a small, deterministic subset of session-relevant examples.

It must not retrieve unrestricted chat transcripts or arbitrary logs as if they were governing context.

Retrieved examples must preserve their class and provenance. They cannot override current schemas, policy, authority, user intent, or the frozen capability inventory.

## 5. Cross-session reconstruction

A new planning session must be reconstructable without relying on the previous frontend conversation.

At minimum, the runtime must:
1. Resolve the applicable PlanningSessionSnapshot.
2. Resolve and verify all referenced schemas, policy, capability inventory, prompt-pack, corpus, and model identity bindings.
3. Reconstruct the exact behavior-affecting planning context.
4. Resolve the versioned retrieval set and its eligible source artifacts.
5. Verify artifact identities and lineage before use.
6. Reject missing, stale, mismatched, corrupt, or unverifiable required context under the applicable retrieval-failure contract.

The user's current request is normalized into a PlanningRequest. Raw conversational phrasing is not substituted for the session snapshot, and broad chat history is not inserted into the snapshot.

The PlanningSessionSnapshot remains a structural context anchor. It must not contain user request text, generated drafts, validation results, escalation content, execution results, broad chat history, raw retrieved passages, or mutable runtime counters.

## 6. Retention, deletion, and archival boundaries

The historical record does not finalize a complete retention/deletion schedule for conversation transcripts, diagnostic logs, or every class of PEIS artifact.

Until those policies are explicitly decided:
- do not infer that all conversation traffic should be retained indefinitely;
- do not infer that deleting a frontend conversation deletes a governed PEIS artifact;
- do not infer that deleting or archiving a PEIS artifact is permitted merely because a frontend conversation was deleted;
- do not mutate immutable artifacts to represent supersession, correction, or recovery;
- use explicit artifact lifecycle, exclusion, quarantine, archival, and supersession rules where those are defined;
- treat missing required artifacts as retrieval/integrity failures, not as permission to silently substitute chat history.

Any future deletion or archival mechanism must respect legal, privacy, security, retention, and applicable governance requirements. This document does not establish a user-data retention period or override a separate data-governance policy.

## 7. Current repository implementation assessment

This is a source inspection of the repository's current default branch. It is not a claim that tests were executed.

### 7.1 Present components

| Component | Source | Finding |
|---|---|---|
| Planning artifact store | `src/peis/planning/artifact_store.py` | Present; JSON-backed validated-plan, failure, and correction directories under a caller-supplied root |
| Planning retrieval | `src/peis/planning/retrieval.py` | Present; selects examples from the planning artifact store |
| Planning conversation engine | `src/peis/planning/conversation_engine.py` | Present; constructs an in-memory conversation log for a bounded agent loop |
| Execution result persistence entry point | `src/peis/execution/persist.py` | Present; delegates to canonical execution-result storage |
| Planning persistence/lifecycle specification | `docs/PLANNING_ARTIFACT_PERSISTENCE_AND_RETRIEVAL_LIFECYCLE.md` | Present; defines operational, behavioral, and learning persistence |
| Multi-agent operating contract | `docs/MULTI_AGENT_OPERATING_AND_CONFLICT_RESOLUTION_CONTRACT.md` | Present; defines conversation/artifact boundary and role authority |
| Gateway API | `src/peis/runtime/gateway/api.py` | Present; accepts a request and returns a single completion response |

### 7.2 Material gaps and implementation defects

1. **No PEIS-owned frontend conversation store was found.** The inspected gateway API accepts messages for a request but does not expose conversation-thread persistence or history retrieval.
2. **The gateway does not demonstrate cross-request conversation reconstruction.** The inspected API extracts the latest user message and invokes a newly constructed orchestrator; it does not bind a durable PEIS conversation/thread record.
3. **The planning ConversationEngine log is in-memory.** It returns a `conversation_log` with agent outputs, but no persistence or durable run-history mechanism is present in that class.
4. **The gateway interaction currently collapses the exchange.** Its API returns one final assistant message; the later historical requirement for visible multi-agent turns and user steering is not implemented by this endpoint.
5. **Gateway-run persistence is configurable but not demonstrated as an integrated history system.** A configuration flag is not evidence of a durable, queryable conversation store with retention and access controls.
6. **Planning artifact storage is not yet fully governed.** The existing lifecycle assessment records missing full schema validation, immutable collision handling, atomic publication, deterministic listing, read-by-ID, and lineage resolution.
7. **Retrieval is not a complete curated-memory implementation.** The current retrieval code uses simple keyword overlap and ID ordering; it does not demonstrate manifest-backed corpus integrity, explicit eligibility, or persisted retrieval-set identity.
8. **Retrieval compaction has known source-field mismatches.** Failure compaction can substitute normalized output for raw output, and correction compaction reads a field that does not match the persisted correction shape.
9. **No relationship-persistence implementation or finalized policy was identified in the inspected repository tree.** The historical Project Index explicitly left that policy unresolved.
10. **No complete retention/deletion/archival contract for conversational diagnostics was identified.** The planning lifecycle lists this as an unresolved decision.

### 7.3 Accurate implementation conclusion

The repository has planning-artifact persistence, basic planning retrieval, an in-memory multi-agent conversation loop, and an API gateway. It does not yet demonstrate a unified persistent conversation-history service, durable active-run transcript/replay, or a complete cross-domain retention and relationship-persistence policy.

The correct conclusion is not that PEIS has no memory or persistence. It is that **planning artifact persistence exists as a first implementation, while frontend conversation continuity, ephemeral run-history governance, and broader relationship-retention policy remain separate and incomplete concerns.**

## 8. Required implementation work

Recommended order:

1. Keep the existing planning-artifact lifecycle as the canonical specification for planning artifacts; do not create a competing generic memory store.
2. Decide whether PEIS needs its own conversation/run record store or whether frontend history remains external with PEIS retaining only governed run references and explicitly selected audit records.
3. Define a typed conversation/run envelope if durable multi-agent history is required, distinguishing user messages, agent messages, control events, approvals, conflicts, and artifact references.
4. Define the retention, access, redaction, export, deletion, and archival policy for each conversation/run record class before enabling durable transcript capture.
5. Ensure user-visible conversation history can reference PEIS artifacts without copying or changing their authority.
6. Implement run IDs and explicit thread/session association for the visible multi-agent interaction flow.
7. Keep intermediate agent outputs non-authoritative; only preserve them as evidence when a defined artifact schema and policy require it.
8. Complete the planning artifact store's schema validation, immutable writes, collision handling, atomic publication, typed reads, and lineage resolution under its existing lifecycle specification.
9. Complete manifest-backed corpus and retrieval-set construction under `PROMPT_PACK_GROUNDING_CORPUS_AND_CURATED_LEARNING_LIFECYCLE.md`.
10. Recover and separately finalize the historical relationship-persistence policy before implementing relationship retention or supersession semantics.
11. Add tests proving that a cold planning session reconstructs its context without chat history, that chat deletion cannot mutate governed artifacts, that retrieval cannot promote conversational text to authority, and that each record class follows its approved retention policy.

## 9. Open decisions — not historical locks

The following remain unresolved in the recovered record and must not be presented as finalized decisions:

1. Whether frontend conversation history is stored solely by Open WebUI or mirrored/referenced by PEIS.
2. Whether PEIS persists full multi-agent transcripts, selected audit events, or only run metadata and governed artifact references.
3. The exact conversation/run record schema and whether raw provider outputs are retained.
4. Retention duration and deletion/archival rules for frontend history, runtime diagnostics, and audit records.
5. The relationship-persistence policy identified as outstanding in the Project Index.
6. Whether a conversation/run ID is included in a planning snapshot or remains descriptive metadata; the historical design recommends environment identity rather than arbitrary chat identity for the PlanningSessionSnapshot.
7. The exact privacy, access-control, export, and redaction rules for stored transcripts and diagnostic records.

These decisions should be recovered from additional historical source material or explicitly decided by the user. They must not be filled in by implementation convenience.

---

**End of Conversation Persistence, Memory, and Retrieval Boundaries.**
