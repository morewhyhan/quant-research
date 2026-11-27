#!/usr/bin/env bash
set -e
cd /mnt/c/Users/why/Desktop/ft_userdata
PY=.venv/bin/python
CFG=quant-research/data/private/v26-study/config-2x2-fixed.json
SP=quant-research/strategies/e0v1e/v26-2x2
BT=/mnt/d/crypto-data/bt
mkdir -p $BT
run () {  # $1 strategy  $2 datadir  $3 timerange  $4 tag
  echo "=== $1 $4"
  PYTHONWARNINGS=ignore $PY -m freqtrade backtesting \
    --config $CFG --strategy-path $SP --strategy "$1" \
    --datadir "$2" --timerange "$3" \
    --backtest-directory $BT --cache none --export trades \
    --export-filename "$BT/$4.json" 2>&1 | tail -25
}
D25=/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive
run E0V1E64_V26_F40_FINAL    $D25 20250101-20260101 bt25_base
run E0V1E64_V26_F40_RNG      $D25 20250101-20260101 bt25_rng
run E0V1E64_V26_F40_RNG_ATR  $D25 20250101-20260101 bt25_rngatr
echo ALLDONE
