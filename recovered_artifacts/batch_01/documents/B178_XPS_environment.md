Yes. The clean solution is:

**stop sharing a mounted `.venv` across machines** and create a **machine-local venv on the XPS**.

Your current `.venv` is wrong because it was created against the mounted Deck path and a different interpreter context:

- `command = /usr/bin/python3 -m venv /home/deck/mnt/xps_peis/.venv`
- but you are running on `/home/kimberly/peis`

That is exactly why startup is dirty.

## Step

On the XPS, rebuild the venv locally and cleanly:

```bash
deactivate 2>/dev/null || true && \
cd /home/kimberly/peis && \
rm -rf .venv && \
python3 -m venv .venv
```

After that, we’ll do the next single step to verify it is actually machine-local and activating correctly.