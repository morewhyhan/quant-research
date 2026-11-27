set -e
cd /mnt/c/Users/why/Desktop/ft_userdata
OUT=/mnt/d/crypto-data/bt_month
mkdir -p $OUT/M02
echo "=== 02"
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_m202602.json --strategy E0V1E64_V26_F20_NOFLOOR --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/union_m/M02 --timerange 20260201-20260301 --backtest-directory $OUT/M02 --cache none --export trades 2>&1 | grep -E 'Tot Profit %|No trades|Error' | head -3
mkdir -p $OUT/M03
echo "=== 03"
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_m202603.json --strategy E0V1E64_V26_F20_NOFLOOR --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/union_m/M03 --timerange 20260301-20260401 --backtest-directory $OUT/M03 --cache none --export trades 2>&1 | grep -E 'Tot Profit %|No trades|Error' | head -3
mkdir -p $OUT/M04
echo "=== 04"
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_m202604.json --strategy E0V1E64_V26_F20_NOFLOOR --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/union_m/M04 --timerange 20260401-20260501 --backtest-directory $OUT/M04 --cache none --export trades 2>&1 | grep -E 'Tot Profit %|No trades|Error' | head -3
mkdir -p $OUT/M05
echo "=== 05"
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_m202605.json --strategy E0V1E64_V26_F20_NOFLOOR --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/union_m/M05 --timerange 20260501-20260601 --backtest-directory $OUT/M05 --cache none --export trades 2>&1 | grep -E 'Tot Profit %|No trades|Error' | head -3
mkdir -p $OUT/M06
echo "=== 06"
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_m202606.json --strategy E0V1E64_V26_F20_NOFLOOR --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/union_m/M06 --timerange 20260601-20260701 --backtest-directory $OUT/M06 --cache none --export trades 2>&1 | grep -E 'Tot Profit %|No trades|Error' | head -3
echo DONESTREAM
