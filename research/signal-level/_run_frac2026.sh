#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_mkcfgpool.py
for S in F20_NOFLOOR F40_NOFLOOR; do
  case $S in
    F20_NOFLOOR) OUT=/mnt/d/crypto-data/bt_f20_2026;;
    F40_NOFLOOR) OUT=/mnt/d/crypto-data/bt_f40n_2026;;
  esac
  echo "=== $S -> $OUT ==="
  .venv/bin/freqtrade backtesting \
    --config quant-research/data/private/cfg_2026_pool.json \
    --strategy-path quant-research/strategies/e0v1e/v26-2x2 \
    --strategy E0V1E64_V26_$S \
    --datadir user_data/data/okx_2026_pool \
    --timerange 20260101-20261127 \
    --backtest-directory $OUT --cache none --export trades 2>&1 | tail -8
done
echo ALLDONE
