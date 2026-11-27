#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
FT=.venv/bin/freqtrade
SP=quant-research/strategies/e0v1e/v3-live
C=quant-research/data/private
O=/mnt/d/crypto-data/bt_v3x
mkdir -p $O/a25nl $O/a25lk $O/a26nl_H1 $O/a26nl_H2 $O/a26lk_H1 $O/a26lk_H2

run(){ # tag cfg datadir timerange out
  echo "### $1 start $(date +%H:%M:%S)"
  $FT backtesting --config $2 --strategy E0V1E_v3 --strategy-path $SP \
    --datadir $3 --timerange $4 --backtest-directory $5 \
    --logfile /tmp/v3x_$1.log --cache none --export trades >/dev/null 2>&1
  echo "### $1 rc=$? $(date +%H:%M:%S)"
}

run a25nl $C/cfg_v3_2025_nolook.json user_data/data/okx_2025_full_server_archive 20250101-20260101 $O/a25nl
run a25lk $C/cfg_v3_2025_look.json   user_data/data/okx_2025_full_server_archive 20250101-20260101 $O/a25lk
run a26nl1 $C/cfg_v3_2026_nolook.json /mnt/d/crypto-data/v3h/H1 20260101-20260701 $O/a26nl_H1
run a26nl2 $C/cfg_v3_2026_nolook.json /mnt/d/crypto-data/v3h/H2 20260701-20261128 $O/a26nl_H2
run a26lk1 $C/cfg_v3_2026_look.json   /mnt/d/crypto-data/v3h/H1 20260101-20260701 $O/a26lk_H1
run a26lk2 $C/cfg_v3_2026_look.json   /mnt/d/crypto-data/v3h/H2 20260701-20261128 $O/a26lk_H2
echo "ALL DONE $(date)"