cd /mnt/c/Users/why/Desktop/ft_userdata
mkdir -p /mnt/d/crypto-data/bt_v3x/a25lk136
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_v3_2025_look136.json \
 --strategy E0V1E_v3 --strategy-path quant-research/strategies/e0v1e/v3-live \
 --datadir user_data/data/okx_2025_full_server_archive --timerange 20250101-20260101 \
 --backtest-directory /mnt/d/crypto-data/bt_v3x/a25lk136 --logfile /tmp/v3x_a25lk136.log --cache none --export trades >/dev/null 2>&1
echo "rc=$? $(date +%H:%M:%S)"