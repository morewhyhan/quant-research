#!/bin/bash
cd /tmp/arb/spot
for s in BTCUSDT ETHUSDT SOLUSDT DOGEUSDT; do
  for m in 01 02 03 04 05 06 07 08 09 10 11 12; do
    f=$s-1d-2025-$m.zip
    [ -s "$f" ] || curl -s -m 45 -x http://127.0.0.1:10810 -o "$f" "https://data.binance.vision/data/spot/monthly/klines/$s/1d/$s-1d-2025-$m.zip"
  done
done
ls -l *.zip | awk '{s+=$5; n++} END {print n" files, "s" bytes"}'
unzip -o -q BTCUSDT-1d-2025-01.zip 2>/dev/null; ls *.csv | wc -l; head -2 $(ls *.csv | head -1)
