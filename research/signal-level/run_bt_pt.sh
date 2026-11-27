#!/usr/bin/env bash
set -e
cd /mnt/c/Users/why/Desktop/ft_userdata
PY=.venv/bin/python
CFG=quant-research/data/private/v26-study/config-2x2-fixed.json
SP=quant-research/strategies/e0v1e/v26-2x2
D25=/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive
D26=/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_combined
run () {  # $1 strategy  $2 tag  $3 datadir  $4 timerange
  BT=/mnt/d/crypto-data/bt_$2
  mkdir -p $BT
  echo "=== $1 -> $BT  ($4)"
  PYTHONWARNINGS=ignore $PY -m freqtrade backtesting \
    --config $CFG --strategy-path $SP --strategy "$1" \
    --datadir "$3" --timerange "$4" \
    --backtest-directory $BT --cache none --export trades 2>&1 | tail -14
}
run E0V1E64_V26_F40_PT     pt_2025 $D25 20250101-20260101
run E0V1E64_V26_F40_FINAL  fin_2026 $D26 20260101-20261026
run E0V1E64_V26_F40_PT     pt_2026 $D26 20260101-20261026
echo ALLDONE
