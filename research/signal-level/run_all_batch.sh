#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
PY=/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python
D=/mnt/c/Users/why/Desktop/ft_userdata/user_data/data
S=/mnt/d/crypto-data/sigval
RES=/mnt/d/crypto-data/batch
mkdir -p $RES
echo "start $(date)" > $RES/status.txt

step () { echo "\n### $1 $(date +%H:%M:%S)" >> $RES/status.txt; }

step "pathlab 2024"
$PY pathlab.py --data-dir $D/okx_2024/futures --pairs $S/pairs_okx_2024_srv.json   --start 2024-01-01 --end 2025-01-01 --year 2024 --out-prefix $S/path_okx_2024 >> $RES/path.log 2>&1
step "pathlab 2025"
$PY pathlab.py --data-dir $D/okx_2025_full_server_archive/futures --pairs $S/pairs_okx_2025_srv.json   --start 2025-01-01 --end 2026-01-01 --year 2025 --out-prefix $S/path_okx_2025 >> $RES/path.log 2>&1
step "pathlab 2026"
$PY pathlab.py --data-dir $D/okx_2026_combined/futures --pairs $S/pairs_okx_2026_srv.json   --start 2026-01-01 --end 2026-10-27 --year 2026 --out-prefix $S/path_okx_2026 >> $RES/path.log 2>&1

step "pathan"
PYTHONWARNINGS=ignore $PY pathan.py > $RES/pathan.log 2>&1

step "tailclass"
PYTHONWARNINGS=ignore $PY tailclass.py > $RES/tailclass.log 2>&1

step "short-only A/B backtests"
bash run_bt_so.sh > $RES/bt_so.log 2>&1

echo "done $(date)" >> $RES/status.txt
echo BATCH_ALLDONE
