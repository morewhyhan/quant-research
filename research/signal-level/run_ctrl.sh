#!/bin/bash
set -e
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
PY=/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python
D=/mnt/c/Users/why/Desktop/ft_userdata/user_data/data
S=/mnt/d/crypto-data/sigval
"$PY" control.py --venue okx --data-dir "$D/okx_2024/futures" --pairs "$S/pairs_okx_2024.json" --start 2024-01-01 --end 2025-01-01 --out "$S/ctrl_okx_2024.ft" 2>&1 | tail -2
"$PY" control.py --venue okx --data-dir "$D/okx_2025_full_server_archive/futures" --pairs "$S/pairs_okx_2025.json" --start 2025-01-01 --end 2026-01-01 --out "$S/ctrl_okx_2025_v3.ft" 2>&1 | tail -2
"$PY" control.py --venue okx --data-dir "$D/okx_2026_combined/futures" --pairs "$S/pairs_okx_2026.json" --start 2026-01-01 --end 2026-10-27 --out "$S/ctrl_okx_2026.ft" 2>&1 | tail -2
echo ALLDONE
