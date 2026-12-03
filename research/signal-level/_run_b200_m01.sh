#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_bin_cfg.py >/dev/null 2>&1
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_b200_25_M01.json --strategy E0V1E64_V26_FIXED200 --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/bm25/M01 --timerange 20250101-20250201 --backtest-directory /mnt/d/crypto-data/bt_b200/M01 --logfile /tmp/b200_M01.log --cache none --export trades 2>&1 | tail -14
echo "--- files ---"; ls /mnt/d/crypto-data/bt_b200/M01