#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python -B - <<'EOF'
import json
c = json.load(open('quant-research/data/private/live-replica/config.json'))
c['dry_run_wallet'] = 1000000
c['max_open_trades'] = 1000
c['stake_amount'] = 'unlimited'
json.dump(c, open('quant-research/data/private/live-replica/config_signals.json','w'), indent=1)
EOF
mkdir -p /mnt/d/crypto-data/bt_replica_signals
PYTHONWARNINGS=ignore .venv/bin/python -m freqtrade backtesting   --config quant-research/data/private/live-replica/config_signals.json   --strategy-path quant-research/strategies/e0v1e/v26-2x2/live-replica   --strategy E0V1E64_V26_F40SCALED_LIVE   --datadir user_data/data/okx_live_replica   --timerange 20261114-20261125   --backtest-directory /mnt/d/crypto-data/bt_replica_signals --cache none --export trades 2>&1 | tail -12
echo SIG_DONE