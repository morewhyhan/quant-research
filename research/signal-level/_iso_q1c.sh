#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
mkdir -p /mnt/d/crypto-data/bt_iso/live_on_pool
.venv/bin/freqtrade backtesting   --config quant-research/data/private/live-replica/config.json   --strategy-path quant-research/strategies/e0v1e/v26-2x2/live-replica   --strategy E0V1E64_V26_F40SCALED_LIVE   --datadir user_data/data/okx_2026_pool_live   --timerange 20260101-20260401 --backtest-directory /mnt/d/crypto-data/bt_iso/live_on_pool --cache none --export trades > /tmp/isoC.log 2>&1
echo "C exit=$?"
