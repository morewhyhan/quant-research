#!/bin/bash
cd /tmp/arb/fund
for s in BTCUSDT ETHUSDT SOLUSDT DOGEUSDT; do
  for m in 01 02 03 04 05 06 07 08 09 10 11 12; do
    f=$s-2025-$m.zip
    [ -s "$f" ] || curl -s -m 45 -x http://127.0.0.1:10810 -o "$f" "https://data.binance.vision/data/futures/um/monthly/fundingRate/$s/$s-fundingRate-2025-$m.zip"
    unzip -o -q "$f" 2>/dev/null
  done
done
ls *.csv | wc -l
