#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata
PY=.venv/bin/python
$PY quant-research/research/signal-level/_bf_slice.py 2>&1 | tail -3
rm -rf /tmp/bt_test; mkdir -p /tmp/bt_test
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_bf200_M202509.json --strategy E0V1E64_V26_FIXED200 --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/bmfull/M202509 --timerange 20250901-20251001 --backtest-directory /tmp/bt_test --logfile /tmp/bt_test.log --cache none --export trades 2>&1 | grep -E "No data|Total profit|TOTAL|Backtesting (with|done)|No trades" | tail -8