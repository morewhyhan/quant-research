#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
tail -6 /tmp/okxpb_M08.log
echo "=== rerun M08"
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_okxpool_b200_25_M08.json --strategy E0V1E64_V26_FIXED200 --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/bm25/M08 --timerange 20250801-20250901 --backtest-directory /mnt/d/crypto-data/bt_okxpool_bin/M08 --logfile /tmp/okxpb_M08b.log --cache none --export trades 2>&1 | tail -6