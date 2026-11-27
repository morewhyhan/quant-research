#!/usr/bin/env bash
set -e
cd /mnt/c/Users/why/Desktop/ft_userdata
PY=.venv/bin/python
CFG=quant-research/data/private/v26-study/config-2x2-fixed.json
SP=quant-research/strategies/e0v1e/v26-2x2
D25=/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive
run () {  # $1 strategy  $2 tag
  BT=/mnt/d/crypto-data/bt_$2
  mkdir -p $BT
  echo "=== $1 -> $BT"
  PYTHONWARNINGS=ignore $PY -m freqtrade backtesting \
    --config $CFG --strategy-path $SP --strategy "$1" \
    --datadir "$D25" --timerange 20250101-20260101 \
    --backtest-directory $BT --cache none --export trades 2>&1 | tail -12
}
run E0V1E64_V26_F40_SO     so_base
run E0V1E64_V26_F40_RNG_SO so_rng
echo ALLDONE
