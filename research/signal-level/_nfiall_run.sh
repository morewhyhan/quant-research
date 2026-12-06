#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata
mkdir -p /mnt/d/crypto-data/bt_nfi_all
export PATH=/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin:$PATH
env -u HTTP_PROXY -u HTTPS_PROXY -u ALL_PROXY -u http_proxy -u https_proxy -u all_proxy \
  .venv/bin/python ft_ext_run/run_offline_nfi.py backtesting \
  --config ft_ext_run/config_nfi_all5.json \
  --strategy-path ft_ext_run/strategies \
  --strategy NostalgiaForInfinityV56 \
  --datadir /mnt/d/crypto-data/nfi_all \
  --timerange 20200901-20261101 \
  --cache none --export trades \
  --backtest-directory /mnt/d/crypto-data/bt_nfi_all
echo "RC=$?"
