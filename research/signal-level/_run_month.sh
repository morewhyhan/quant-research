set -e
cd /mnt/c/Users/why/Desktop/ft_userdata
OUT=/mnt/d/crypto-data/bt_month
mkdir -p $OUT
for m in 01 02 03 04 05 06 07 08 09 10 11; do
  S=2026${m}01
  case $m in 02) E=20260301;; 03) E=20260401;; 04) E=20260501;; 05) E=20260601;; 06) E=20260701;; 07) E=20260801;; 08) E=20260901;; 09) E=20261001;; 10) E=20261101;; 11) E=20261128;; esac
  mkdir -p $OUT/M$m
  echo "=== $m $S-$E"
  .venv/bin/freqtrade backtesting \
    --config quant-research/data/private/cfg_m2026${m}.json \
    --strategy E0V1E64_V26_F20_NOFLOOR \
    --strategy-path quant-research/strategies/e0v1e/v26-2x2 \
    --datadir user_data/data/okx_2026_union \
    --timerange ${S}-${E} \
    --backtest-directory $OUT/M$m \
    --cache none --export trades 2>&1 | grep -E "Total profit|Trades|Absolute Drawdown|No trades|Error" | head -6
done
echo ALLDONE
