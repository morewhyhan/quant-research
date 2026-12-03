#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_mk_widthcfg.py
FT=.venv/bin/freqtrade
SP=quant-research/strategies/e0v1e/v26-2x2
C=quant-research/data/private
O=/mnt/d/crypto-data/bt_width
mkdir -p "$O"
run(){
  mkdir -p "$O/$1"
  echo "### $1 start $(date +%H:%M:%S)"
  $FT backtesting --config "$2" --strategy E0V1E64_V26_FIXED200 --strategy-path "$SP" --datadir "$3" --timerange "$4" --backtest-directory "$O/$1" --logfile "/tmp/bw_$1.log" --cache none --export trades >/dev/null 2>&1
  echo "### $1 rc=$? $(date +%H:%M:%S)"
}
for V in w100 w150 age60; do
for i in 01 02 03 04 05 06 07 08 09 10 11 12; do
  n=$((10#$i+1)); if [ $n -eq 13 ]; then EN=20260101; else EN=2025$(printf %02d $n)01; fi
  run "$V"_M$i "$C/cfg_$V"_M$i.json /mnt/d/crypto-data/v3m25/M$i 2025${i}01-"$EN"
done; done
echo ALLDONE $(date)