cd /mnt/c/Users/why/Desktop/ft_userdata
mkdir -p /mnt/d/crypto-data/bt_2025_f20
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_2025_f20.json --strategy E0V1E64_V26_F20_NOFLOOR --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir user_data/data/okx_2025_full_server_archive --timerange 20250101-20260101 --backtest-directory /mnt/d/crypto-data/bt_2025_f20 --cache none --export trades > /tmp/bt25.log 2>&1
echo exit=$?; grep -E 'Tot Profit %' /tmp/bt25.log | tail -1
