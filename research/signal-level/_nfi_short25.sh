#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata
for S in NFI_SHORT_AUTHORED NFI_SHORT_MIRROR; do
  for m in 01 02 03 04 05 06 07 08 09 10 11 12; do
    out=/mnt/d/crypto-data/bt_nfi25s/$S/M$m
    mkdir -p $out
    ny=$(date -d "2025-$m-01 +1 month" +%Y%m%d)
    env -u HTTP_PROXY -u HTTPS_PROXY -u http_proxy -u https_proxy -u ALL_PROXY -u all_proxy \
      .venv/bin/python ft_ext_run/run_offline_nfi.py backtesting \
      --config ft_ext_run/config_nfi25_M$m.json \
      --strategy $S \
      --strategy-path quant-research/strategies/nfi-v56 \
      --datadir /mnt/d/crypto-data/nfi25/M$m \
      --timerange "2025$m""01-$ny" \
      --cache none --export trades \
      --backtest-directory $out > $out/run.log 2>&1
    echo "$S M$m rc=$?"
  done
done
echo ALLDONE
