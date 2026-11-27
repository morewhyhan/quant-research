#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
OUT=/mnt/d/crypto-data/bt_scaled_2026
mkdir -p $OUT
PYTHONWARNINGS=ignore .venv/bin/python -m freqtrade backtesting \
  --config quant-research/data/private/live-replica/config.json \
  --strategy-path quant-research/strategies/e0v1e/v26-2x2/live-replica \
  --strategy E0V1E64_V26_F40SCALED_LIVE \
  --datadir user_data/data/okx_2026_full \
  --timerange 20260101-20261128 \
  --backtest-directory $OUT --cache none --export trades 2>&1 | tail -40
echo BACKTEST_DONE
ls -lt $OUT | head -3
