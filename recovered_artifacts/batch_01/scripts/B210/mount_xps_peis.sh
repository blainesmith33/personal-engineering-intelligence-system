#!/usr/bin/env bash
set -e

MNT="/home/deck/mnt/xps_peis"
REMOTE="kimberly@192.168.1.253:/home/kimberly/peis"

echo "[PEIS] Mounting XPS PEIS..."

# Ensure mount point exists
mkdir -p "$MNT"

# Unmount if stale
if mountpoint -q "$MNT"; then
  echo "[PEIS] Already mounted, unmounting first..."
  fusermount -u "$MNT" || true
fi

# Mount
sshfs "$REMOTE" "$MNT"

echo "[PEIS] Mounted at $MNT"
