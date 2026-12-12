# PROJECT_STATUS — PEIS

**Assessment date:** 2026-12-11  
**Assessment scope:** Published GitHub `main`, source tree, architecture documentation, README, and historical archive inventory.  
**Assessed GitHub baseline:** `2a08f763a7e962983ed9700f7da94fc9fcdf67ce`  
**Status:** Advanced architecture with substantial but partially integrated implementation. Not a completed or production-ready environment.

## Executive assessment

PEIS (Personal Engineering Intelligence System) is a governed personal engineering operating environment. Its purpose is to connect human objectives and accumulated engineering knowledge to traceable decisions, validated plans, bounded execution, recorded outcomes, and reusable engineering experience.

PEIS is not simply a chatbot, coding agent, project tracker, or model router. AI systems may interpret, retrieve, reason, propose, and provide bounded corrections. Deterministic PEIS software enforces contracts and admissibility. The human retains authority over objectives, priorities, policy, approval, and consequential action.

The repository contains substantial foundations, but the separate deterministic orchestration, model-assisted planning, PlanRecord execution, and FastAPI gateway paths are not yet connected into one verified request-to-plan-to-authorized-execution workflow. The intended shared Open WebUI multi-model environment is also not established.

## Current repository inventory

At the assessed GitHub `main` revision:

| Inventory | Count |
|---|---:|
| Tracked files | 190 |
| `extracted_chats/` files | 26 |
| `docs/` files | 20 |
| `recovered_artifacts/` files | 45 |
| Python test modules under `src/peis/tests/` | 21 |

These counts describe the published branch assessed above. They do not include additional files or commits reported in the separate local Codex recovery workspace.

## Implemented foundations

### Core governance and records

- `src/peis/core/`: authority classifications, evidence bindings, determinism envelopes, shared stop-state definitions, and cross-module enforcement.
- Structured `EvaluationRecord`, `DecisionRecord`, and `PlanRecord` models and builders.
- Typed deterministic runtime orchestration and cross-module contract validation.
- JSON artifact storage and loading.
- `StopDecision` and the shared `StopState` algebra.

### Capability-bound execution

- `src/peis/execution/`: explicit `CapabilityRegistry`, plan executor, CLI, execution-result records, and persistence.
- Execution is restricted to registered handlers; arbitrary model-generated shell commands are not dynamically executed.
- The CLI accepts an existing serialized `PlanRecord`, resolves the repository root and repository-local Python interpreter, dispatches registered capabilities, and persists an `ExecutionResultRecord`.
- Seven default CLI capabilities are registered: `noop`, `run_pytest`, `identify_next_task`, `summarize_current_blocker`, `review_repo_state`, `review_runtime_surface`, and `review_recent_artifacts`.

### Model-assisted planning

- `src/peis/planning/`: planning-session snapshot construction, local-model invocation, retrieval, prompt-pack construction, draft generation, structural/capability validation, bounded adjudication, and planning-artifact persistence.
- Planning artifacts include validated-plan, failure, and correction evidence.
- This is a separate implementation path; it is not yet verified as operational end to end.

### Runtime gateway

- `src/peis/runtime/gateway/`: FastAPI endpoints `/health`, `/v1/models`, and `/v1/chat/completions`.
- Local Ollama and OpenAI provider adapters are present.
- The gateway currently provides a separate bounded model-orchestration prototype. It does not invoke the canonical `PlanningRuntime`, convert its output into the authoritative `PlanRecord`, and pass that record through the governed execution CLI.

## Material implementation gaps

1. **Planning capability registration defect:** `src/peis/planning/contracts.py` calls `_register_default_capabilities(registry)`, but the implementation in `src/peis/execution/cli.py` requires a `repo_root` keyword argument. The planning capability-validation path is therefore not currently verified as runnable.
2. **Planning retrieval maturity:** current retrieval uses deterministic keyword-overlap ranking. It does not yet implement the full typed, eligibility-filtered, session-bound retrieval design described by the architecture.
3. **Capability snapshots:** the live registry exists, but a dedicated immutable `CapabilityInventorySnapshot` lifecycle and its binding to a `PlanningSessionSnapshot` remain incomplete.
4. **Planning-to-execution integration:** the model-assisted planning result is not yet connected through an explicit validated conversion into the canonical `PlanRecord` and governed execution path.
5. **Gateway integration:** the gateway remains separate from the canonical planning/execution pipeline. Its existence does not establish completed multi-agent interaction or execution.
6. **Human approval lifecycle:** authorization checks exist in parts of the plan/executor path, but a distinct persisted `ApprovalRecord` lifecycle is absent.
7. **Stop artifact lifecycle:** `StopDecision` and `StopState` are implemented; a separate persisted `StopArtifact` lifecycle is absent.
8. **Execution configuration lifecycle:** a distinct persisted `ExecutionConfigRecord` lifecycle is absent.
9. **Test coverage:** the current tree has 21 test modules covering core contracts, records, storage, execution, and typed runtime orchestration. There are no dedicated direct test modules for the planning package or runtime gateway.
10. **Packaging and portability:** `pyproject.toml` does not declare all runtime dependencies imported by the application. Launch scripts contain machine-specific paths and/or SSH host assumptions.
11. **Continuity integration:** boundaries between frontend conversation history, transient agent exchanges, governed PEIS artifacts, and retrieval memory are documented. Integration with the broader knowledge, memory, corpus-ingestion, and retrieval infrastructure remains incomplete.
12. **Operator experience:** the intended shared Open WebUI environment, observable multi-model collaboration, user interruption, and human hand-back behavior are not established as complete.

## Architecture and authority boundaries

The architecture distinguishes:

- Conversation from authoritative planning.
- Advisory or descriptive information from authoritative evidence.
- A valid plan from an authorized plan.
- A model proposal from a human decision.
- A registered capability from an arbitrary command.
- Persisting an example from promoting it to authority.

The intended operating cycle is:

```text
Human objective
  → continuity and retrieval
  → grounded reasoning and planning
  → deterministic validation
  → human authorization when required
  → bounded capability execution
  → persisted results, evaluation, and learning
```

The complete cycle is an architectural target, not a claim that every stage is currently integrated.

PEIS is one component of the broader blAIne ecosystem. Its intended role is engineering intelligence and governed action. Knowledge preservation and continuity are related responsibilities of surrounding infrastructure such as KGI; raw conversation storage, corpus ingestion, vector databases, and the chat interface are not automatically PEIS-owned subsystems.

## Historical evidence and artifact recovery

The repository retains `extracted_chats/` and `recovered_artifacts/` as historical provenance. The recovery objective is preservation, not modernization or silent recreation.

Recovery must preserve individual versions and distinguish:

- artifacts demonstrably created;
- decisions made and implemented;
- decisions made but not implemented;
- optional or exploratory ideas never adopted;
- proposals, rejected approaches, superseded versions, and unresolved questions;
- gaps where the historical record is incomplete.

A recovered document or historical model suggestion does not automatically become current policy or a binding implementation requirement. Provenance and authority status must remain explicit.

**Synchronization boundary:** The assessment above describes GitHub `main` at `2a08f763a7e962983ed9700f7da94fc9fcdf67ce`. Additional recovery work has been performed in a separate local Codex workspace, but it is not present in the visible GitHub `main` branch reviewed here. Those local commits and files must not be counted as published or independently verified until synchronized and audited. Historical recovery should remain open until all identified conversations and artifacts have been reconciled.

## Verification evidence and limits

- The project history records a strongest verified checkpoint of **149/149 automated tests passing**.
- Tests were not rerun for this assessment.
- The 149/149 result is historical evidence, not proof of the current branch's test status or complete system integration.
- The source-level findings above are repository inspection findings; they are not a substitute for executing the affected paths.
- No claim is made here that the planning package, gateway, complete multi-model environment, or end-to-end engineering lifecycle is operational.

## Priorities

1. Preserve and synchronize the outstanding historical recovery work without overwriting individual versions or losing provenance.
2. Complete the historical artifact inventory, including discussed-but-unimplemented decisions and optional ideas that need investigation.
3. Correct the planning capability-registration call and add direct planning tests.
4. Define and test the validated planning-result-to-`PlanRecord` contract.
5. Connect planning to execution only through explicit authority, evidence, determinism, stop-state, and authorization checks.
6. Decide and test whether the FastAPI gateway becomes an entry point to the canonical planning pipeline or remains a separate model-orchestration service.
7. Add direct gateway tests and verify provider configuration, bounded interaction, output validation, and error behavior.
8. Implement the required capability-inventory snapshot and session-binding lifecycle.
9. Resolve and implement the approval, execution-configuration, and persisted stop-artifact lifecycles if they remain canonical requirements.
10. Mature typed retrieval, immutable artifact identity, curation, and evidence-backed learning.
11. Complete portable dependency declarations, launch configuration, and operator setup.
12. Verify the intended Open WebUI multi-model interaction and human hand-back behavior.
13. Validate the integrated environment against real engineering work, not only isolated test objectives.

## Continuity rules

- Preserve human authority and the distinction between validity, authorization, and execution.
- Do not treat model output or retrieved material as authoritative by default.
- Do not silently promote proposals, optional ideas, or historical suggestions into binding requirements.
- Preserve every recovered artifact version and its provenance.
- Keep unimplemented decisions and unresolved questions visible.
- Distinguish published GitHub state, local unpushed work, historical test evidence, and current runtime verification.
- Update this document when verified implementation or synchronization state changes.

See [README.md](README.md) for the full system model, architecture, implementation-path descriptions, historical context, and detailed limitations.
