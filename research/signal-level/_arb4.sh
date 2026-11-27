#!/bin/bash
cd /tmp/arb/spot
for s in BTCUSDT ETHUSDT SOLUSDT DOGEUSDT; do
  for m in 01 02 03 04 05 06 07 08 09 10 11 12; do
    f=$s-1d-2025-$m.zip
    if [ ! -s "$f" ] || [ $(stat -c%s "$f") -lt 1000 ]; then
      curl -s -m 60 -x http://127.0.0.1:10810 -o "$f" "https://data.binance.vision/data/spot/monthly/klines/$s/1d/$s-1d-2025-$m.zip"
    fi
  done
done
for f in *.zip; do unzip -o -q "$f" 2>/dev/null; done
echo "zips $(ls *.zip | wc -l)  csv $(ls *.csv | wc -l)"
ls -l *.zip | awk '$5<1000 {print "SMALL", $9}'
