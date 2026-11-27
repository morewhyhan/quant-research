#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
run() {
  mkdir -p $5/$2
  .venv/bin/freqtrade backtesting \
    --config quant-research/data/private/cfg_pool_$2.json \
    --strategy-path quant-research/strategies/e0v1e/v26-2x2 \
    --strategy E0V1E64_V26_$1 \
    --datadir user_data/data/okx_2026_pool \
    --timerange $3-$4 --backtest-directory $5/$2 --cache none --export trades > /tmp/bt_$1_$2.log 2>&1
  echo "$1 $2 exit=$? $(ls $5/$2/*.zip 2>/dev/null | wc -l) zip"
}
for Q in Q1 Q2 Q3 Q4; do
  case $Q in
    Q1) A=20260101; B=20260401;;
    Q2) A=20260401; B=20260701;;
    Q3) A=20260701; B=20261001;;
    Q4) A=20261001; B=20261127;;
  esac
  run F20_NOFLOOR $Q $A $B /mnt/d/crypto-data/bt_q_f20 &
  run F40_NOFLOOR $Q $A $B /mnt/d/crypto-data/bt_q_f40 &
  wait
done
echo ALLDONE
