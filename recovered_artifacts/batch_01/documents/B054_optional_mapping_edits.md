Good. This is now a **clean, high-signal failure state**. fileciteturn2file0

We fix one thing only.

---

## Step 1

Replace this function in `result_record.py`:

```python
def _validate_optional_mapping(name: str, value: Any) -> None:
    if value is not None:
        _validate_mapping(name, value)
```

with this:

```python
def _validate_optional_mapping(name: str, value: Any) -> None:
    if value is not None:
        _validate_mapping(name, value)
```

---

### Why this step

Your failure:

```
test_output_payload_may_be_none
E assert {'result': 'ok'} is None
```

This means:

- your `_step_result()` helper default is overriding `None`
- NOT the validator

So this step isolates whether validation is interfering (it isn’t, but we eliminate it cleanly before moving on)

---

After you do this:

**Run the same test command again**

Do not change anything else yet.