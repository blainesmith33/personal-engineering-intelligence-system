Understood.

I will stop making you pull each next action out manually.

## Step 1

Replace `src/peis/execution/executor.py` with the full file I gave you last.

## Step 2

Run the executor-related tests immediately after replacing it:

```bash
cd /home/deck/mnt/xps_peis && \
source .venv/bin/activate && \
python -m pytest -q src/peis/tests/test_execution_result_record.py src/peis/tests/test_executor.py
```

## Step 3

If `test_executor.py` fails, paste that file next, because it now almost certainly still expects the old `PlanExecutionResult` / `StepExecutionResult` surface.

## Step 4

After executor tests pass, run the full suite:

```bash
cd /home/deck/mnt/xps_peis && \
source .venv/bin/activate && \
python -m pytest -q
```

## Step 5

Once that passes, the next implementation target is storage integration for `ExecutionResultRecord`.

That means the next likely files in sequence are:

- `src/peis/storage/...` artifact store module
- `src/peis/tests/...` storage test module

Send me the `pytest` output from Step 2, or paste `test_executor.py`, and I will continue in this exact step-by-step format without making you prompt for every next move.