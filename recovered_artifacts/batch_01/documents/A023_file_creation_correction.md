Correct. Those files do **not** exist yet.

The only reason they came up is that I was naming the **next possible layer** after core. I should have separated that from actual scaffold instructions.

Your current scaffold is already correct:

```text
src/peis/
    __init__.py
    core/
        __init__.py
        authority.py
        determinism.py
        enforcement.py
        evidence.py
        stop_states.py
        validation.py
```

If you want to create the **next-layer placeholder files now**, run this:

```bash
touch /home/deck/mnt/xps_peis/src/peis/decision_record.py \
      /home/deck/mnt/xps_peis/src/peis/evaluation_record.py \
      /home/deck/mnt/xps_peis/src/peis/plan_record.py
```

That would make your tree become:

```text
src/peis/
    __init__.py
    decision_record.py
    evaluation_record.py
    plan_record.py
    core/
        __init__.py
        authority.py
        determinism.py
        enforcement.py
        evidence.py
        stop_states.py
        validation.py
```

My recommendation: **do not create those three yet** unless you want to move immediately into the first artifact layer.

So the exact answer is:

- your original 7 files are already the correct scaffold
- no additional files are required yet
- the command above is only for the next layer, if you want it scaffolded now

If you want to stay strict, the next thing is not a new filename suggestion. It is the full content for `enforcement.py`.