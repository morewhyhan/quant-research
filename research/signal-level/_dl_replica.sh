#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
mkdir -p user_data/data/okx_live_replica
PYTHONWARNINGS=ignore .venv/bin/python -m freqtrade download-data   --config quant-research/data/private/live-replica/config.json   --datadir user_data/data/okx_live_replica   --timeframes 5m --timerange 20261020-20261125 --trading-mode futures 2>&1 | tail -40
echo DOWNLOAD_DONE