#!/bin/bash
set -e
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
PY=/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python
D=/mnt/c/Users/why/Desktop/ft_userdata/user_data/data
S=/mnt/d/crypto-data/sigval
"$PY" run.py --venue okx --data-dir "$D/okx_2024/futures" --pairs "$S/pairs_okx_2024_all.json" --start 2024-01-01 --end 2025-01-01 --out "$S/sig_okx_2024_all.ft" 2>&1 | tail -1
"$PY" run.py --venue okx --data-dir "$D/okx_2025_full_server_archive/futures" --pairs "$S/pairs_okx_2025_all.json" --start 2025-01-01 --end 2026-01-01 --out "$S/sig_okx_2025_all.ft" 2>&1 | tail -1
"$PY" run.py --venue okx --data-dir "$D/okx_2026_combined/futures" --pairs "$S/pairs_okx_2026_all.json" --start 2026-01-01 --end 2026-10-27 --out "$S/sig_okx_2026_all.ft" 2>&1 | tail -1
echo ALLDONE
