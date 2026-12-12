Use a single `touch` command to create all files at once.

From your Steam Deck (mounted path):

```bash
touch /home/deck/mnt/xps_peis/src/peis/core/{authority.py,query_analysis.py,evidence.py,relationships.py,validation.py,determinism.py,types.py}
```

---

## 🔍 Verify

```bash
ls /home/deck/mnt/xps_peis/src/peis/core
```

You should see:

```text
__init__.py
authority.py
query_analysis.py
evidence.py
relationships.py
validation.py
determinism.py
types.py
```

---

## 🧭 Alternative (if brace expansion fails)

```bash
touch /home/deck/mnt/xps_peis/src/peis/core/authority.py
touch /home/deck/mnt/xps_peis/src/peis/core/query_analysis.py
touch /home/deck/mnt/xps_peis/src/peis/core/evidence.py
touch /home/deck/mnt/xps_peis/src/peis/core/relationships.py
touch /home/deck/mnt/xps_peis/src/peis/core/validation.py
touch /home/deck/mnt/xps_peis/src/peis/core/determinism.py
touch /home/deck/mnt/xps_peis/src/peis/core/types.py
```

---

After this:

👉 Go to IMP chat  
👉 Start Phase 1 with `authority.py`  

You're now fully staged for implementation.