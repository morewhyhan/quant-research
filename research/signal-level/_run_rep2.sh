#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
run() {
  name=$1
  cfg=$2
  extra=$3
  mkdir -p /mnt/d/crypto-data/$name
  PYTHONWARNINGS=ignore .venv/bin/python -m freqtrade backtesting     --config "quant-research/data/private/live-replica/$cfg"     --strategy-path quant-research/strategies/e0v1e/v26-2x2/live-replica     --strategy E0V1E64_V26_F40SCALED_LIVE     --datadir user_data/data/okx_live_replica     --timerange 20261114-20261125     --backtest-directory /mnt/d/crypto-data/$name --cache none --export trades $extra 2>&1 | tail -5
  echo "--- done $name"
}
run bt_rep2 config.json ""
run bt_rep2p config.json "--enable-protections"
run bt_rep2s config_signals.json ""
echo ALL_DONE