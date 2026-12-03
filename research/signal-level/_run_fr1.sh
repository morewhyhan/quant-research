#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_bf_cols.py 2>&1 | tail -8
echo "--- funding url test:"
curl -sS -x http://127.0.0.1:10810 -o /tmp/fr.zip -w "%{http_code} %{size_download}\n" "https://data.binance.vision/data/futures/um/monthly/fundingRate/BTCUSDT/BTCUSDT-fundingRate-2021-01.zip"
unzip -p /tmp/fr.zip 2>/dev/null | head -4