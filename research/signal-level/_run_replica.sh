#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
mkdir -p /mnt/d/crypto-data/bt_replica
PYTHONWARNINGS=ignore .venv/bin/python -m freqtrade backtesting   --config quant-research/data/private/live-replica/config.json   --strategy-path quant-research/strategies/e0v1e/v26-2x2/live-replica   --strategy E0V1E64_V26_F40SCALED_LIVE   --datadir user_data/data/okx_live_replica   --timerange 20261114-20261125   --backtest-directory /mnt/d/crypto-data/bt_replica --cache none --export trades 2>&1 | tail -30
echo BT_DONE