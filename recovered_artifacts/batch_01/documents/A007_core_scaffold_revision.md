Yes. A few of those are premature.

For the **Phase 1 PEIS core foundation**, I would make `src/peis/core/` look like this:

```text
src/peis/core/
    __init__.py
    authority.py
    stop_states.py
    determinism.py
    evidence.py
    validation.py
```

Remove these now:

```text
query_analysis.py
relationships.py
types.py
```

Why:

- `query_analysis.py` is not a foundational core-governance module. That belongs later, closer to retrieval/orchestration/runtime behavior.
- `relationships.py` is too ambiguous for the current phase and usually indicates domain modeling that should come after the base invariants are locked.
- `types.py` is a bad early catch-all. It becomes a junk drawer fast, and the name is too generic.

Keep these:

- `authority.py` — authoritative vs advisory vs descriptive boundaries
- `stop_states.py` — shared stop-state algebra
- `determinism.py` — determinism envelope and reproducibility contract
- `evidence.py` — evidence snapshot / policy snapshot / evidence reference primitives
- `validation.py` — shared hard-fail validation helpers

Add now:

- `stop_states.py`

So the exact action is:

- keep `__init__.py`
- keep `authority.py`
- keep `determinism.py`
- keep `evidence.py`
- keep `validation.py`
- add `stop_states.py`
- delete `query_analysis.py`
- delete `relationships.py`
- delete `types.py`

If you want, I’ll give you the exact `rm` + `touch` commands next, one step at a time.