#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python -B quant-research/research/signal-level/_nfi_build25maj.py
.venv/bin/python -B quant-research/research/signal-level/_nfi_mk25maj.py
run() { # $1 strategy $2 slots
  out=/mnt/d/crypto-data/bt_nfi25maj/$1_$2
  mkdir -p $out
  env -u HTTP_PROXY -u HTTPS_PROXY -u http_proxy -u https_proxy -u ALL_PROXY -u all_proxy \
    .venv/bin/python ft_ext_run/run_offline_nfi.py backtesting \
    --config ft_ext_run/config_nfi25maj$2.json --strategy $1 \
    --strategy-path quant-research/strategies/nfi-v56 \
    --datadir /mnt/d/crypto-data/nfi25maj --timerange 20250101-20260101 \
    --cache none --export trades --backtest-directory $out > $out/run.log 2>&1
  echo "$1 slots=$2 rc=$?"
}
run NostalgiaForInfinityV56 1
run NostalgiaForInfinityV56 5
run NFI_SHORT_MIRROR 5
echo ALLDONE
