Understood. That’s the correct protocol.

We are now moving out of **core primitives** and into the **first artifact layer**.

---

# Next documents to create

These are the **minimum viable artifact surfaces** that actually *use* the core system:

- `decision_record.py` → authoritative decision artifact (first priority)
- `evaluation_record.py` → evaluation context (inputs → decision)
- `plan_record.py` → forward actions / execution intent

---

# Create them now

Run:

```bash
touch /home/deck/mnt/xps_peis/src/peis/decision_record.py \
      /home/deck/mnt/xps_peis/src/peis/evaluation_record.py \
      /home/deck/mnt/xps_peis/src/peis/plan_record.py
```

---

# What we do next

We **do NOT implement all three at once**.

We go in correct order:

1. **decision_record.py** ← first (this anchors everything)
2. evaluation_record.py
3. plan_record.py

---

If you're ready:

`.` → I will give you the full implementation for `decision_record.py` (this is where everything you built actually becomes real).