#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
mkdir -p /mnt/d/crypto-data/bt_iso/{live_on_full,f20_on_pool_q1}
# A: 原 live 策略 + live 币池 + okx_2026_full（复现旧基准）
.venv/bin/freqtrade backtesting   --config quant-research/data/private/live-replica/config.json   --strategy-path quant-research/strategies/e0v1e/v26-2x2/live-replica   --strategy E0V1E64_V26_F40SCALED_LIVE   --datadir user_data/data/okx_2026_full   --timerange 20260101-20260401 --backtest-directory /mnt/d/crypto-data/bt_iso/live_on_full --cache none --export trades > /tmp/isoA.log 2>&1 &
# B: 原 live 策略 + 新池 + 新数据目录（同季度）
.venv/bin/freqtrade backtesting   --config quant-research/data/private/cfg_pool_Q1.json   --strategy-path quant-research/strategies/e0v1e/v26-2x2/live-replica   --strategy E0V1E64_V26_F40SCALED_LIVE   --datadir user_data/data/okx_2026_pool   --timerange 20260101-20260401 --backtest-directory /mnt/d/crypto-data/bt_iso/f20_on_pool_q1 --cache none --export trades > /tmp/isoB.log 2>&1 &
wait
echo ISO_DONE
