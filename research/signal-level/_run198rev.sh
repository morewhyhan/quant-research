#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_mk198rev.py
.venv/bin/freqtrade backtesting \
  --config quant-research/data/private/cfg_v3live198rev.json \
  --strategy-path quant-research/research/signal-level/livestrat \
  --strategy E0V1E64_V26_V3_CLOSEONLY \
  --datadir user_data/data/okx_2026_full \
  --timerange 20260707-20261114 \
  --backtest-directory /mnt/d/crypto-data/bt_v3close198rev \
  --cache none --export trades 2>&1 | tail -12
