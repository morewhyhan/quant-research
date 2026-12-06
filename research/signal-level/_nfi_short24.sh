#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata
rm -rf /mnt/d/crypto-data/bt_nfi_short
for S in NFI_SHORT_AUTHORED NFI_SHORT_MIRROR; do
  out=/mnt/d/crypto-data/bt_nfi_short/$S
  mkdir -p $out
  env -u HTTP_PROXY -u HTTPS_PROXY -u http_proxy -u https_proxy -u ALL_PROXY -u all_proxy \
    .venv/bin/python ft_ext_run/run_offline_nfi.py backtesting \
    --config ft_ext_run/config_nfi5.json \
    --strategy $S \
    --strategy-path quant-research/strategies/nfi-v56 \
    --datadir /mnt/d/crypto-data/nfi2024 \
    --timerange 20240101-20250101 \
    --cache none --export trades \
    --backtest-directory $out > $out/run.log 2>&1
  echo "$S rc=$?"
  grep -i "resolved strategy" $out/run.log | head -2
done
echo ALLDONE
