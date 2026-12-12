Yes. There is a better way.

This is **not** supposed to be part of normal startup. The problem is not “PEIS startup is cumbersome.” The problem is:

**your XPS `.venv` is broken or malformed.**

Evidence:
- after `source .venv/bin/activate`, `which python` still returned `/usr/bin/python`
- that means activation is not giving you a real isolated interpreter

So the correct model is:

- **one-time repair** of the Python environment on the XPS
- after that, startup becomes simple again

What normal startup should look like after the fix:

```bash
ssh kimberly@192.168.1.253
cd /home/kimberly/peis
source .venv/bin/activate
python -m peis.execution.cli --help
```

Or even a single alias/script later.

## Step

Run this exact command on the XPS now so we can confirm the broken venv target before rebuilding it:

```bash
readlink -f .venv/bin/python && \
ls -l .venv/bin/python3 2>/dev/null || true && \
cat .venv/pyvenv.cfg
```