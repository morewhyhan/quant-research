#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
for Q in Q1 Q2 Q3 Q4; do
  case $Q in
    Q1) A=20260101; B=20260401;;
    Q2) A=20260401; B=20260701;;
    Q3) A=20260701; B=20261001;;
    Q4) A=20261001; B=20261127;;
  esac
  mkdir -p /mnt/d/crypto-data/bt_livepool_q/$Q
  .venv/bin/freqtrade backtesting     --config quant-research/data/private/live-replica/config.json     --strategy-path quant-research/strategies/e0v1e/v26-2x2     --strategy E0V1E64_V26_F20_NOFLOOR     --datadir user_data/data/okx_2026_full     --timerange $A-$B --backtest-directory /mnt/d/crypto-data/bt_livepool_q/$Q --cache none --export trades > /tmp/bt_lp_$Q.log 2>&1
  echo "livepool $Q exit=$? $(ls /mnt/d/crypto-data/bt_livepool_q/$Q/*.zip 2>/dev/null | wc -l)"
done
echo LP_DONE
