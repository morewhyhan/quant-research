#!/bin/bash
cd /tmp/arb/spot
for s in BTCUSDT ETHUSDT; do
  for m in 01 02 03 04 05 06 07 08 09 10 11 12; do
    csv=$s-1d-2024-$m.csv
    if [ ! -s "$csv" ]; then
      for i in 1 2 3; do
        curl -s -m 70 -x http://127.0.0.1:10810 -o "x.zip" "https://data.binance.vision/data/spot/monthly/klines/$s/1d/$s-1d-2024-$m.zip"
        if [ -s "x.zip" ] && [ $(stat -c%s x.zip) -gt 1000 ]; then unzip -o -q x.zip; break; fi
      done
      echo "retry $s $m -> $(ls $csv 2>/dev/null)"
    fi
  done
done
echo "total 2024: $(ls *-1d-2024-*.csv | wc -l)"
