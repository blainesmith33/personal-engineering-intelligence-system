# ExecutionResultRecord design lock

**1. Authoritative schema pattern**

Use the **same canonical structural contract** as the other authoritative artifacts.

Top-level shape:

- `schema_version`
- `execution_result_record_id`
- `artifact_type`
- `authority`
- `evidence`
- `determinism`
- `plan_record_id`
- `decision_record_id`
- `subject_id`
- `execution_status`
- `step_results`
- `summary`
- optional `rationale`
- optional `emitted_by`

Do **not** introduce `created_at_utc` right now. That would weaken determinism unless treated as descriptive-only, and Phase 1 has been built around deterministic artifact identity.

**2. Artifact naming**

Canonical artifact type string:

- `execution_result_record`

**3. ID generation**

Use a dedicated deterministic builder:

- `make_execution_result_id(payload: Mapping[str, Any]) -> str`

Format:

- `execution_result_<hash>`

Derived from canonicalized contents, same pattern as the other artifact IDs.

**4. Plan binding**

Bind:

- `plan_record_id` — required
- `decision_record_id` — required
- `subject_id` — required

Do **not** bind `evaluation_record_id` in v1. The execution surface acts on the plan, and the plan already binds back to the decision lineage.

**5. Execution granularity**

Produce **one ExecutionResultRecord per full plan execution**.

It contains all step results for that run.

Do **not** make per-step execution records in v1.

**6. Step result shape**

Each step result must include:

- `step_index`
- `step_id`
- `action_type`
- `status`
- `input_payload`
- `output_payload`
- `error`

Nothing else in v1.

Do **not** add `started_at_utc` / `finished_at_utc` yet.

**7. Timing determinism**

Wall-clock timestamps are **not allowed** in the canonical artifact for v1.

Reason: they break deterministic identity unless explicitly excluded, and nothing else in the current system uses that split yet.

If you want timing later, add it as a clearly descriptive block excluded from ID derivation in a later phase.

**8. Execution status vocabulary**

Plan-level statuses:

- `SUCCEEDED`
- `PARTIAL`
- `FAILED`
- `SKIPPED`

Step-level statuses:

- `SUCCEEDED`
- `FAILED`
- `SKIPPED`

Do not add `BLOCKED` here. Human-gating is already enforced before execution. If execution did not proceed because authorization was missing, that should surface as a failure to construct or execute, not a separate execution-result state in v1.

**9. Stop-state interaction**

Execution status is **separate** from stop-state algebra.

Do **not** add a stop-state field to `ExecutionResultRecord`.

Reason: stop-state governs evaluation/decision/plan admissibility. Execution result reports what happened when an already-admissible plan was executed.

**10. Failure encoding**

For failed steps, store a structured error object:

- `error_type`
- `message`

Optional:
- `details`

No raw traceback in v1.

So `error` is either:
- `None`
- or a mapping with the fields above

**11. Capability output normalization**

Step outputs must remain **JSON-mapping only**.

That matches the registry invariant already enforced. Do not broaden it.

**12. Input echoing**

Persist executed step inputs **verbatim** as the normalized mapping actually sent to the capability.

That is required for auditability.

**13. Evidence and policy binding**

Bind directly to the **same**:

- `evidence_snapshot_id`
- `policy_snapshot_id`

through the same `evidence` block as the source plan.

Hard-fail on mismatch.

No execution-specific runtime context block in v1.

**14. Determinism envelope fields**

Reuse the exact plan determinism envelope in v1.

Do **not** extend it yet with:
- capability registry fingerprint
- executor version hash
- execution surface version

Those are good future hardening fields, but adding them now would require expanding the whole determinism contract. For this step, keep execution bound to the inherited deterministic context.

**15. Storage keying**

Use the same storage pattern.

Namespace:

- `execution_result_record`

So storage path becomes:

- `<root>/execution_result_record/<execution_result_record_id>.json`

**16. Replay intent**

For v1, replay/audit support means:

- sufficient to inspect exactly what happened

It does **not** mean the artifact alone must be sufficient to rerun execution without the original plan.

So audit-grade inspection, not standalone replay execution.

**17. Partial execution**

If a plan has 5 steps and step 3 fails:

- include results for steps 1–3 only
- do **not** create placeholder results for steps 4–5

Plan-level `execution_status` becomes:

- `PARTIAL` if at least one step succeeded before failure
- `FAILED` if the first executed step failed immediately

Also include a required terminal execution summary field at the top level via `summary`.

**18. Executor contract**

The executor should return an **ExecutionResultRecord object directly**.

That keeps execution in the same artifact discipline as the rest of the system and avoids another loose raw-data surface.

**19. Schema layer**

For `result_record.py`, include:

- dataclass/model
- validators
- builder helpers
- serialization helpers

All in one file, same style as the current artifact files.

Do not split it yet.

**20. Test scope for this step**

First pass should cover:

- artifact construction + invariants
- executor integration
- deterministic ID behavior

Storage round-trip should be the next immediate test step after the artifact is in place.

## Net result

So `ExecutionResultRecord` should be:

- authoritative
- deterministic
- plan-execution scoped
- step-auditable
- timestamp-free
- storage-compatible
- executor-returned directly

## Next documents to create

Run:

```bash
touch /home/deck/mnt/xps_peis/src/peis/execution/result_record.py \
      /home/deck/mnt/xps_peis/src/peis/tests/test_execution_result_record.py
```

In the new IMP chat, start with:

`Implement src/peis/execution/result_record.py using the locked decisions above.`
