#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
FT=.venv/bin/freqtrade
SP=quant-research/strategies/e0v1e/v26-2x2
C=quant-research/data/private
O=/mnt/d/crypto-data/bt_fx200
mkdir -p $O
run(){
  mkdir -p $O/$1
  echo "### $1 start $(date +%H:%M:%S)"
  $FT backtesting --config $2 --strategy E0V1E64_V26_FIXED200 --strategy-path $SP --datadir $3 --timerange $4 --backtest-directory $O/$1 --logfile /tmp/f200_$1.log --cache none --export trades >/dev/null 2>&1
  echo "### $1 rc=$? $(date +%H:%M:%S)"
}
for i in 01 02 03 04 05 06 07 08 09 10 11 12; do
  n=$((10#$i+1))
  if [ $n -eq 13 ]; then EN=20260101; else EN=2025$(printf %02d $n)01; fi
  run y25M$i $C/cfg_20025_M$i.json /mnt/d/crypto-data/v3m25/M$i 2025${i}01-$EN
done
for i in 01 02 03 04 05 06 07 08 09 10 11; do
  n=$((10#$i+1))
  if [ $n -eq 12 ]; then EN=20261201; else EN=2026$(printf %02d $n)01; fi
  run y26M$i $C/cfg_20026_M$i.json /mnt/d/crypto-data/union_m/M$i 2026${i}01-$EN
done
echo ALLDONE $(date)
