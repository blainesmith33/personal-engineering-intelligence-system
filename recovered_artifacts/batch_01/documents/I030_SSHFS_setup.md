Correct—this depends on **where that filesystem actually lives**.

Right now your setup is:

- Steam Deck = control node  
- XPS (192.168.1.253) = compute / storage node  
- `/home/deck/mnt/xps_cics/` = mounted from XPS  

So the question is:

> Do you want **PEIS to live on the XPS (recommended)** or locally on the Deck?

---

# 🧭 RECOMMENDED: PUT PEIS ON THE XPS

This aligns with your architecture:

- XPS = RAG + pipelines + storage  
- PEIS = infrastructure controlling those systems  

👉 So PEIS should live on the same machine as execution.

---

# 🔧 STEP 1 — SSH INTO XPS

You already have:

- Host: `192.168.1.253`  
- User: `kimberly`

So from Steam Deck:

```bash
ssh kimberly@192.168.1.253
```

---

# 🔧 STEP 2 — CREATE DIRECTORY (ON XPS)

Once inside XPS:

```bash
mkdir -p /home/kimberly/peis/src/peis/core
```

---

# 📍 IMPORTANT CORRECTION

Do **NOT** use:

```bash
/home/deck/mnt/peis/
```

That path is:
- local to Steam Deck
- not authoritative for compute

---

## ✅ Correct authoritative path:

```bash
/home/kimberly/peis/
```

---

# 🔄 OPTIONAL (BUT VERY USEFUL)

Mount it back to Steam Deck for editing:

```bash
mkdir -p /home/deck/mnt/xps_peis
sshfs kimberly@192.168.1.253:/home/kimberly/peis /home/deck/mnt/xps_peis
```

Now you get:

- XPS = execution + storage  
- Deck = editing + control  

---

# 🧱 FINAL STRUCTURE

On XPS:

```bash
/home/kimberly/peis/
└── src/peis/core/
```

On Deck (mounted):

```bash
/home/deck/mnt/xps_peis/
```

---

# 🧭 NEXT STEP

After creating the directory:

👉 Go to new IMP chat  
👉 Start Phase 1  
👉 Generate `authority.py`

---

# ⚠️ QUICK SANITY CHECK

If you want to verify you're on the right machine:

```bash
hostname
```

You should see your XPS hostname (not Steam Deck).

---

If you want next:

I can define:
- exact Python package init structure (`__init__.py`)
- venv setup on XPS
- how this plugs into your existing CICS environment cleanly

Just say.