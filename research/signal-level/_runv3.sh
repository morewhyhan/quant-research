#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
FT=.venv/bin/freqtrade
SP=quant-research/strategies/e0v1e/v3-live
mkdir -p /mnt/d/crypto-data/bt_v3_2025 /mnt/d/crypto-data/bt_v3_2026

echo "=== 2025 no-lookahead (136 coins) start $(date)"
$FT backtesting --config quant-research/data/private/cfg_2025_prior.json \
  --strategy E0V1E_v3 --strategy-path $SP \
  --datadir user_data/data/okx_2025_full_server_archive \
  --timerange 20250101-20260101 \
  --backtest-directory /mnt/d/crypto-data/bt_v3_2025 \
  --cache none --export trades 2>&1 | tail -40

echo "=== 2026 no-lookahead (180 coins) start $(date)"
$FT backtesting --config quant-research/data/private/cfg_2026_pool.json \
  --strategy E0V1E_v3 --strategy-path $SP \
  --datadir user_data/data/okx_2026_pool \
  --timerange 20260101-20261128 \
  --backtest-directory /mnt/d/crypto-data/bt_v3_2026 \
  --cache none --export trades 2>&1 | tail -40

echo "=== all done $(date)"