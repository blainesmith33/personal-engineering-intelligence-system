You ran the **Deck-side mount commands on the XPS**, so both errors make sense.

- `/home/deck/...` does not exist on the XPS for your user
- `sshfs` is missing on the XPS, but you do not need it there for this step

## What to do now

### On the XPS, create the authoritative project root
Run this on the XPS:

```bash
mkdir -p /home/kimberly/peis/src/peis/core
```

Then verify:

```bash
ls -R /home/kimberly/peis | head -50
```

### Only if you want it mounted on the Steam Deck for editing
Do this later, from the **Steam Deck**, not from the XPS:

```bash
mkdir -p /home/deck/mnt/xps_peis
sudo pacman -S --needed sshfs
sshfs kimberly@192.168.1.253:/home/kimberly/peis /home/deck/mnt/xps_peis
```

If your Deck does not use `pacman` in the normal way, tell me what shell/session you are using there and I’ll give you the exact command for that environment.

## Short version of the boundary

- **XPS**: `/home/kimberly/peis` = authoritative project location
- **Steam Deck**: `/home/deck/mnt/xps_peis` = optional mount for convenience

## Next immediate command
On the XPS, run:

```bash
mkdir -p /home/kimberly/peis/src/peis/core
```

Then paste the output of:

```bash
find /home/kimberly/peis -maxdepth 3 -type d | sort
```