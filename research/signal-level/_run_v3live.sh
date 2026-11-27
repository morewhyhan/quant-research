set -e
cd /mnt/c/Users/why/Desktop/ft_userdata
export PATH=$PWD/.venv/bin:$PATH
mkdir -p /mnt/d/crypto-data/bt_v3live
nohup .venv/bin/freqtrade backtesting \
  --config quant-research/data/private/cfg_v3live.json \
  --strategy-path quant-research/research/signal-level/livestrat \
  --strategy E0V1E64_V26_GATED_DYNAMIC_RECOVERY_LIVE \
  --datadir user_data/data/okx_2026_full \
  --timerange 20260707-20261114 \
  --backtest-directory /mnt/d/crypto-data/bt_v3live \
  --cache none --export trades > /mnt/d/crypto-data/bt_v3live/run.log 2>&1 &
echo started $!
