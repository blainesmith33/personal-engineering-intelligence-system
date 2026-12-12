That is correct.

From the Steam Deck, the mounted working path should be:

```bash
/home/deck/mnt/xps_peis/src/peis/core/
```

That corresponds to the authoritative XPS path:

```bash
/home/kimberly/peis/src/peis/core/
```

So your setup is now:

- **Authoritative project root on XPS:** `/home/kimberly/peis/`
- **Mounted edit/view path on Steam Deck:** `/home/deck/mnt/xps_peis/`

And the Phase 1 files belong here:

```bash
/home/deck/mnt/xps_peis/src/peis/core/
```

Specifically:

- `authority.py`
- `query_analysis.py`
- `evidence.py`
- `relationships.py`
- `validation.py`
- `determinism.py`

You are ready to start Phase 1. The next clean step is to create the package scaffolding before the first schema file:

```bash
mkdir -p /home/deck/mnt/xps_peis/src/peis/core
touch /home/deck/mnt/xps_peis/src/peis/__init__.py
touch /home/deck/mnt/xps_peis/src/peis/core/__init__.py
```

After that, start with `authority.py`.