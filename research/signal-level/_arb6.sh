#!/bin/bash
cd /tmp/arb/fund
for s in BTCUSDT ETHUSDT SOLUSDT DOGEUSDT; do
  for m in 01 02 03 04 05 06 07 08 09 10 11 12; do
    csv=$s-fundingRate-2025-$m.csv
    [ -s "$csv" ] && continue
    for i in 1 2 3; do
      curl -s -m 60 -x http://127.0.0.1:10810 -o "t.zip" "https://data.binance.vision/data/futures/um/monthly/fundingRate/$s/$s-fundingRate-2025-$m.zip"
      if [ -s "t.zip" ] && [ $(stat -c%s t.zip) -gt 200 ]; then unzip -o -q t.zip; break; fi
    done
  done
done
echo "csv total: $(ls *.csv | wc -l)"
