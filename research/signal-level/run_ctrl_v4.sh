#!/bin/bash
set -e
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
PY=/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python
D=/mnt/c/Users/why/Desktop/ft_userdata/user_data/data
S=/mnt/d/crypto-data/sigval
set -- "$D/okx_2024/futures 2024 2024-01-01 2025-01-01" "$D/okx_2025_full_server_archive/futures 2025 2025-01-01 2026-01-01" "$D/okx_2026_combined/futures 2026 2026-01-01 2026-10-27"
for spec in "$@"; do
  read -r DD YR A B <<< "$spec"
  echo "=== $YR start $(date +%H:%M:%S)"
  "$PY" control.py --venue okx --data-dir "$DD" --pairs "$S/pairs_okx_${YR}_srv.json" --start "$A" --end "$B" --out "$S/ctrl_okx_${YR}_srv.ft" 2>&1 | tail -2
done
echo ALLDONE
