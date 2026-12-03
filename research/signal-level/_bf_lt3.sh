#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata
PY=.venv/bin/python
$PY - <<'EOF'
import json
p="quant-research/data/private/cfg_bf200_M202307.json"
c=json.load(open(p))
c["exchange"]["_ft_has_params"]={"uses_leverage_tiers": False}
json.dump(c,open("/tmp/cfg_test307.json","w"),indent=1)
print("pairs",len(c["exchange"]["pair_whitelist"]))
EOF
rm -rf /tmp/bt_test2; mkdir -p /tmp/bt_test2
timeout 900 .venv/bin/freqtrade backtesting --config /tmp/cfg_test307.json --strategy E0V1E64_V26_FIXED200 --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/bmfull/M202307 --timerange 20230701-20230801 --backtest-directory /tmp/bt_test2 --logfile /tmp/bt_test2.log --cache none --export trades 2>&1 | grep -E "ERROR|Total profit %|Backtesting (with|done)|No data" | tail -6