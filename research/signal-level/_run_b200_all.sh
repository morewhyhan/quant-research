#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
FT=.venv/bin/freqtrade
SP=quant-research/strategies/e0v1e/v26-2x2
C=quant-research/data/private
O=/mnt/d/crypto-data/bt_b200
mkdir -p $O
for i in 01 02 03 04 05 06 07 08 09 10 11 12; do
  n=$((10#$i+1))
  if [ $n -eq 13 ]; then EN=20260101; else EN=2025$(printf %02d $n)01; fi
  mkdir -p $O/M$i
  echo "### M$i start $(date +%H:%M:%S)"
  $FT backtesting --config $C/cfg_b200_25_M$i.json --strategy E0V1E64_V26_FIXED200 --strategy-path $SP --datadir /mnt/d/crypto-data/bm25/M$i --timerange 2025${i}01-$EN --backtest-directory $O/M$i --logfile /tmp/b200_M$i.log --cache none --export trades >/dev/null 2>&1
  echo "### M$i rc=$? $(date +%H:%M:%S)"
done
echo "=== BACKTESTS DONE $(date) ==="
.venv/bin/python quant-research/research/signal-level/_bin_res.py 2>&1 | tail -60
echo "B200_ALLDONE $(date)"