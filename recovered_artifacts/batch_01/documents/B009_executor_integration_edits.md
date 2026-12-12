Good. That completes the **artifact layer** for execution.

Next step is immediate and mechanical: **integrate the artifact into the executor** so execution no longer returns loose data.

---

## NEXT TARGET (NO DRIFT)

Update:

```
src/peis/execution/executor.py
```

### Required outcome

Executor must:

- Execute plan steps (already exists)
- Collect step results (already exists in some form)
- **Build and return `ExecutionResultRecord` (new requirement)**
- Never return raw dicts / loose structures

---

## REQUIRED CHANGES (PRECISE)

### 1. Import

```python
from peis.execution.result_record import build_execution_result_record
```

---

### 2. Step result normalization (enforce contract)

Every step result MUST match:

```python
{
    "step_index": int,
    "step_id": str,
    "action_type": str,
    "status": "SUCCEEDED" | "FAILED" | "SKIPPED",
    "input_payload": Mapping,
    "output_payload": Mapping | None,
    "error": None | {
        "error_type": str,
        "message": str,
        "details": optional Mapping
    }
}
```

No extra fields.

---

### 3. Execution loop → collect results

Canonical pattern:

```python
step_results = []

for idx, step in enumerate(plan.steps):
    try:
        output = capability_registry.execute(step.action_type, step.input_payload)

        step_results.append({
            "step_index": idx,
            "step_id": step.step_id,
            "action_type": step.action_type,
            "status": "SUCCEEDED",
            "input_payload": step.input_payload,
            "output_payload": output,
            "error": None,
        })

    except Exception as e:
        step_results.append({
            "step_index": idx,
            "step_id": step.step_id,
            "action_type": step.action_type,
            "status": "FAILED",
            "input_payload": step.input_payload,
            "output_payload": None,
            "error": {
                "error_type": type(e).__name__,
                "message": str(e),
            },
        })
        break
```

No timestamps. No mutation.

---

### 4. Derive execution_status

Strict rules:

```python
if not step_results:
    execution_status = "SKIPPED"
elif all(s["status"] == "SUCCEEDED" for s in step_results):
    execution_status = "SUCCEEDED"
elif step_results[0]["status"] == "FAILED":
    execution_status = "FAILED"
else:
    execution_status = "PARTIAL"
```

---

### 5. Build summary

```python
summary = {
    "steps_total": len(step_results),
    "steps_succeeded": sum(1 for s in step_results if s["status"] == "SUCCEEDED"),
    "steps_failed": sum(1 for s in step_results if s["status"] == "FAILED"),
    "steps_skipped": sum(1 for s in step_results if s["status"] == "SKIPPED"),
}
```

---

### 6. Build artifact (CRITICAL)

```python
result = build_execution_result_record(
    authority=plan.authority,
    evidence=plan.evidence,
    determinism=plan.determinism,
    plan_record_id=plan.plan_record_id,
    decision_record_id=plan.decision_record_id,
    subject_id=plan.subject_id,
    execution_status=execution_status,
    step_results=step_results,
    summary=summary,
    emitted_by="executor_v1",
)
```

---

### 7. Return value

```python
return result
```

No alternative return paths.

---

## HARD REQUIREMENTS

- No raw dict returns
- No timestamps
- No mutation of plan
- No advisory data
- Determinism preserved
- Failures MUST be captured as structured error objects
- Execution stops on first failure (v1 rule)

---

## TEST IMPACT

After this change:

You will need to update or add:

```
src/peis/tests/test_executor.py
```

New expectations:

- Executor returns `ExecutionResultRecord`
- Deterministic ID across identical runs
- Proper PARTIAL vs FAILED behavior
- Error structure validation

---

## STOP CONDITION

Once executor returns `ExecutionResultRecord` and tests pass:

→ Execution layer becomes **fully artifact-bound**

That closes the loop:

```
Evaluation → Decision → Plan → ExecutionResultRecord
```

---

Proceed with:

**Provide full replacement of `executor.py`**

(or paste your current file and I will produce the exact replacement)