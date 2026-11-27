#!/bin/bash
cd /tmp/arb/spot
for s in BTCUSDT ETHUSDT; do
  for m in 01 02 03 04 05 06 07 08 09 10 11 12; do
    f=$s-1d-2024-$m.zip; csv=$s-1d-2024-$m.csv
    [ -s "$csv" ] && continue
    for i in 1 2 3; do
      curl -s -m 60 -x http://127.0.0.1:10810 -o "$f" "https://data.binance.vision/data/spot/monthly/klines/$s/1d/$s-1d-2024-$m.zip"
      if [ -s "$f" ] && [ $(stat -c%s "$f") -gt 1000 ]; then unzip -o -q "$f"; break; fi
    done
  done
done
echo "2024 csv: $(ls *-1d-2024-*.csv 2>/dev/null | wc -l)"
