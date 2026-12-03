#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata
FT=.venv/bin/freqtrade
SP=quant-research/strategies/e0v1e/v26-2x2
C=quant-research/data/private
O=/mnt/d/crypto-data/bt_bhist
D=/mnt/d/crypto-data/bmfull
PY=.venv/bin/python
L=/mnt/d/crypto-data/bfhist.log
echo "=== START $(date) ===" | tee -a $L

if [ ! -f /mnt/d/crypto-data/bin_qv_hist.csv ]; then
  echo "### qv $(date)" | tee -a $L
  $PY quant-research/research/signal-level/_bf_qv.py 2>&1 | tail -20 | tee -a $L
fi
echo "### pool $(date)" | tee -a $L
$PY quant-research/research/signal-level/_bf_pool.py 2>&1 | tee -a $L
echo "### slice $(date)" | tee -a $L
$PY quant-research/research/signal-level/_bf_slice.py 2>&1 | tail -30 | tee -a $L
echo "### cfg $(date)" | tee -a $L
$PY quant-research/research/signal-level/_bf_cfg.py 2>&1 | tail -5 | tee -a $L

MONTHS=$($PY -c "import json;print(' '.join(sorted(json.load(open('/mnt/d/crypto-data/bin_pools_hist.json'))['pools'])))")
mkdir -p $O
for m in $MONTHS; do
  y=${m:0:4}; mm=${m:4:2}
  ny=$(date -d "$y-$mm-01 +1 month" +%Y%m%d)
  echo "### M$m start $(date +%H:%M:%S)" | tee -a $L
  ok=0
  for try in 1 2 3; do
    mkdir -p $O/M$m
    $FT backtesting --config $C/cfg_bf200_M$m.json --strategy E0V1E64_V26_FIXED200 --strategy-path $SP --datadir $D/M$m --timerange ${m}01-$ny --backtest-directory $O/M$m --logfile /tmp/bf_${m}.log --cache none --export trades >/dev/null 2>&1
    rc=$?
    if [ $rc -eq 0 ]; then ok=1; break; fi
    echo "### M$m rc=$rc try=$try $(date +%H:%M:%S)" | tee -a $L
    sleep 20
  done
  echo "### M$m done ok=$ok $(date +%H:%M:%S)" | tee -a $L
done

echo "=== BACKTESTS DONE $(date) ===" | tee -a $L
$PY quant-research/research/signal-level/_bf_res.py 2>&1 | tail -40 | tee -a $L
echo "BF_ALLDONE $(date)" | tee -a $L
