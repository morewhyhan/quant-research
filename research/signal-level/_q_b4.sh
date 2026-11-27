#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
OUT=/mnt/d/crypto-data/bt_prior_2025
mkdir -p $OUT
PYTHONWARNINGS=ignore .venv/bin/python -m freqtrade backtesting   --config quant-research/data/private/cfg_2025_prior.json   --strategy-path quant-research/strategies/e0v1e/v26-2x2   --strategy E0V1E64_V26_F40_FINAL   --datadir user_data/data/okx_2025_full_server_archive   --timerange 20250101-20260101   --backtest-directory $OUT --cache none --export trades 2>&1 | tail -25
echo BT2025_DONE
