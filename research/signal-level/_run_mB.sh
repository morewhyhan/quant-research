set -e
cd /mnt/c/Users/why/Desktop/ft_userdata
OUT=/mnt/d/crypto-data/bt_month
mkdir -p $OUT/M07
echo "=== 07"
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_m202607.json --strategy E0V1E64_V26_F20_NOFLOOR --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/union_m/M07 --timerange 20260701-20260801 --backtest-directory $OUT/M07 --cache none --export trades 2>&1 | grep -E 'Tot Profit %|No trades|Error' | head -3
mkdir -p $OUT/M08
echo "=== 08"
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_m202608.json --strategy E0V1E64_V26_F20_NOFLOOR --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/union_m/M08 --timerange 20260801-20260901 --backtest-directory $OUT/M08 --cache none --export trades 2>&1 | grep -E 'Tot Profit %|No trades|Error' | head -3
mkdir -p $OUT/M09
echo "=== 09"
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_m202609.json --strategy E0V1E64_V26_F20_NOFLOOR --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/union_m/M09 --timerange 20260901-20261001 --backtest-directory $OUT/M09 --cache none --export trades 2>&1 | grep -E 'Tot Profit %|No trades|Error' | head -3
mkdir -p $OUT/M10
echo "=== 10"
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_m202610.json --strategy E0V1E64_V26_F20_NOFLOOR --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/union_m/M10 --timerange 20261001-20261101 --backtest-directory $OUT/M10 --cache none --export trades 2>&1 | grep -E 'Tot Profit %|No trades|Error' | head -3
mkdir -p $OUT/M11
echo "=== 11"
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_m202611.json --strategy E0V1E64_V26_F20_NOFLOOR --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/union_m/M11 --timerange 20261101-20261129 --backtest-directory $OUT/M11 --cache none --export trades 2>&1 | grep -E 'Tot Profit %|No trades|Error' | head -3
echo DONESTREAM
