Understood. To remove ambiguity before `src/peis/execution/result_record.py`, these are the only questions that matter.

1. **Authoritative schema pattern**
Should `ExecutionResultRecord` follow the exact same structural contract as your other canonical artifacts, meaning:
`schema_version`, `record_id`, `created_at_utc`, `artifact_type`, `authority block`, `evidence_snapshot_id`, `policy_snapshot_id`, `determinism envelope`, payload body?
Or does execution use a distinct top-level shape?

2. **Artifact naming**
What is the canonical artifact type string?
Examples:
- `execution_result_record`
- `execution_result`
- `ExecutionResultRecord`

3. **ID generation**
How should `record_id` be derived?
Examples:
- deterministic hash of canonicalized contents
- separate `make_execution_result_record_id(...)`
- UUID-like but deterministic from envelope inputs

4. **Plan binding**
Should the artifact bind only:
- `plan_record_id`
or also:
- `decision_record_id`
- `evaluation_record_id`
if present in the originating plan?

5. **Execution granularity**
Is one `ExecutionResultRecord` produced:
- per full plan execution, containing all step results
or
- per individual step execution?

6. **Step result shape**
What is the required per-step payload?
At minimum I need to know whether each step result must include:
- `step_index`
- `step_id`
- `capability_name`
- `status`
- `input_payload`
- `output_payload`
- `error`
- `started_at_utc`
- `finished_at_utc`

7. **Timing determinism**
Are wall-clock execution timestamps allowed in the artifact?
That affects determinism directly.
If timestamps are allowed, are they descriptive-only and excluded from ID derivation, or must the artifact be fully deterministic and therefore avoid runtime timestamps in hashed identity?

8. **Execution status vocabulary**
What are the allowed plan-level statuses?
Examples:
- `SUCCEEDED`
- `PARTIAL`
- `FAILED`
- `BLOCKED`
- `SKIPPED`

And step-level statuses separately, if different.

9. **Stop-state interaction**
If execution fails, does `ExecutionResultRecord` carry a stop-state field from the authoritative algebra, or is execution status intentionally separate from stop-state resolution?

10. **Failure encoding**
For failed steps, should errors be stored as:
- normalized string message only
- structured object with `error_type`, `message`, `details`
- both raw and normalized forms

11. **Capability output normalization**
Must step outputs be JSON-mapping only, matching the registry invariant already enforced?
Or may `ExecutionResultRecord` store scalar/list outputs after normalization?

12. **Input echoing**
Should the artifact persist the executed step inputs verbatim for auditability, or only persist normalized summaries / references?

13. **Evidence and policy binding**
Do execution result artifacts bind directly to:
- the same `evidence_snapshot_id` and `policy_snapshot_id` as the source plan
with hard-fail on mismatch,
or may execution introduce its own runtime context block?

14. **Determinism envelope fields**
Should `ExecutionResultRecord` reuse the exact plan determinism envelope, or extend it with execution-specific fields such as:
- capability registry fingerprint
- executor version hash
- execution surface version

15. **Storage keying**
Should storage treat `ExecutionResultRecord` exactly like the other artifacts with the same store/load API pattern, or does it need a distinct collection/path namespace?

16. **Replay intent**
Does “replay/audit support” mean:
- the artifact must be sufficient to inspect what happened
or
- the artifact must be sufficient to deterministically re-run execution without consulting the original plan?

17. **Partial execution**
If a plan has 5 steps and step 3 fails, should the artifact include:
- results for steps 1–3 only
- placeholder results for steps 4–5 as unexecuted
- a required terminal execution summary block

18. **Executor contract**
Should the executor return:
- an `ExecutionResultRecord` object directly
or
- raw execution data that is then wrapped into the artifact by a builder layer?

19. **Schema layer**
Do you want `result_record.py` to include:
- dataclass/model
- validators
- builder
all in one file,
or only the canonical artifact object with surrounding integration elsewhere?

20. **Test scope for this step**
For the first implementation pass, do you want tests to cover only:
- artifact construction + invariants
or also:
- executor integration
- storage round-trip
- deterministic ID behavior
in the same step?

Once you answer these, I can continue cleanly with no redesign drift.