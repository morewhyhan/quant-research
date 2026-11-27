#!/bin/bash
mkdir -p /tmp/fr && cd /tmp/fr && rm -f *.zip *.csv
for m in 01 02 03 04 05 06 07 08 09 10 11 12; do
  curl -s -m 45 -x http://127.0.0.1:10810 -o BTC-2025-$m.zip "https://data.binance.vision/data/futures/um/monthly/fundingRate/BTCUSDT/BTCUSDT-fundingRate-2025-$m.zip"
done
ls -l *.zip | awk '{print $5, $9}'
