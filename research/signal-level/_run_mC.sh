cd /mnt/c/Users/why/Desktop/ft_userdata
OUT=/mnt/d/crypto-data/bt_month
for m in 03 04 05 06 07 08 09 10 11; do
  case $m in 03) S=20260301; E=20260401;; 04) S=20260401; E=20260501;; 05) S=20260501; E=20260601;; 06) S=20260601; E=20260701;; 07) S=20260701; E=20260801;; 08) S=20260801; E=20260901;; 09) S=20260901; E=20261001;; 10) S=20261001; E=20261101;; 11) S=20261101; E=20261129;; esac
  mkdir -p $OUT/M$m
  .venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_m2026${m}.json --strategy E0V1E64_V26_F20_NOFLOOR --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/union_m/M${m} --timerange ${S}-${E} --backtest-directory $OUT/M${m} --cache none --export trades > /tmp/bt_m${m}.log 2>&1
  echo "=== $m exit=$? $(grep -E 'Tot Profit %' /tmp/bt_m${m}.log | tail -1)"
done
echo ALLDONE
