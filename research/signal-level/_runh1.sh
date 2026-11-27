cd /mnt/c/Users/why/Desktop/ft_userdata
mkdir -p /mnt/d/crypto-data/bt_clean26/H1
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_2026_pool.json --strategy E0V1E64_V26_F40_FINAL --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/union_m/H1 --timerange 20260101-20260701 --backtest-directory /mnt/d/crypto-data/bt_clean26/H1 --cache none --export trades > /tmp/bt_h1.log 2>&1
echo exit=$? ; grep -E 'Tot Profit %|Total profit' /tmp/bt_h1.log | tail -2
