#!/bin/bash
mkdir -p /tmp/arb/spot /tmp/arb/fund && cd /tmp/arb/spot
for s in BTCUSDT ETHUSDT SOLUSDT DOGEUSDT; do
  curl -s -m 60 -x http://127.0.0.1:10810 -o "$s-1d-2025.zip" "https://data.binance.vision/data/spot/yearly/klines/$s/1d/$s-1d-2025.zip"
done
ls -l *.zip | awk '{print $5, $9}'
unzip -o -q BTCUSDT-1d-2025.zip && head -2 BTCUSDT-1d-2025.csv
