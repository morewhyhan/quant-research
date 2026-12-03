#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata
PY=.venv/bin/python
cp /tmp/qv_test.csv /mnt/d/crypto-data/bin_qv_hist.csv
$PY quant-research/research/signal-level/_bf_pool.py 2>&1 | tail -6
$PY quant-research/research/signal-level/_bf_slice.py 2 2>&1 | tail -5
$PY quant-research/research/signal-level/_bf_cfg.py 2>&1 | tail -2
ls /mnt/d/crypto-data/bmfull/ | head -5
D=/mnt/d/crypto-data/bmfull/M202509
cat quant-research/data/private/cfg_bf200_M202509.json | $PY -c "import json,sys;d=json.load(sys.stdin);print(len(d[\"exchange\"][\"pair_whitelist\"]),d[\"exchange\"][\"pair_whitelist\"][:3],d[\"strategy\"])"
mkdir -p /tmp/bt_test
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_bf200_M202509.json --strategy E0V1E64_V26_FIXED200 --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir $D --timerange 20250901-20251001 --backtest-directory /tmp/bt_test --logfile /tmp/bt_test.log --cache none --export trades 2>&1 | tail -18