#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
mkdir -p /mnt/d/crypto-data/bt_steady_m10
.venv/bin/freqtrade backtesting -c quant-research/data/private/cfg_pp26_M10.json --strategy E0V1E64_V26_STEADY12 --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/union_m/M10 --timerange 20261001-20261101 --backtest-directory /mnt/d/crypto-data/bt_steady_m10 --cache none --export trades > /tmp/steady_m10.log 2>&1
echo rc=$?