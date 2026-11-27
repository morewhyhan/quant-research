#!/bin/bash
mkdir -p /tmp/fr2 && cd /tmp/fr2
for s in ETHUSDT SOLUSDT DOGEUSDT XRPUSDT BNBUSDT LINKUSDT AVAXUSDT PEPEUSDT; do
  f=$s-2025-11.zip
  if [ ! -s "$f" ]; then curl -s -m 50 -x http://127.0.0.1:10810 -o "$f" "https://data.binance.vision/data/futures/um/monthly/fundingRate/$s/$s-fundingRate-2025-11.zip"; fi
  [ -s "$f" ] || curl -s -m 50 -x http://127.0.0.1:10810 -o "$f" "https://data.binance.vision/data/futures/um/monthly/fundingRate/$s/$s-fundingRate-2025-11.zip"
  unzip -o -q "$f" 2>/dev/null
done
ls *.csv | wc -l
