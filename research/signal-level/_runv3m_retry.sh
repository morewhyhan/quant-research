#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
FT=.venv/bin/freqtrade
SP=quant-research/strategies/e0v1e/v3-live
C=quant-research/data/private
O=/mnt/d/crypto-data/bt_v3m
run(){ mkdir -p $O/$1; echo "### $1 $(date +%H:%M:%S)"; $FT backtesting --config $2 --strategy E0V1E_v3 --strategy-path $SP --datadir $3 --timerange $4 --backtest-directory $O/$1 --logfile /tmp/v3m_$1.log --cache none --export trades >/dev/null 2>&1; echo "### $1 rc=$? $(date +%H:%M:%S)"; }
run y25M08 $C/cfg_v3m25_M08.json /mnt/d/crypto-data/v3m25/M08 20250801-20250901
run y26M01 $C/cfg_v3m26_M01.json /mnt/d/crypto-data/union_m/M01 20260101-20260201
run y26M03 $C/cfg_v3m26_M03.json /mnt/d/crypto-data/union_m/M03 20260301-20260401
run y26M06 $C/cfg_v3m26_M06.json /mnt/d/crypto-data/union_m/M06 20260601-20260701
run y26M08 $C/cfg_v3m26_M08.json /mnt/d/crypto-data/union_m/M08 20260801-20260901
echo DONE