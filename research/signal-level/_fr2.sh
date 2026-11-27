#!/bin/bash
cd /tmp/fr
for m in 02 06 07 09 10 12; do
  [ -s BTC-2025-$m.zip ] || curl -s -m 60 -x http://127.0.0.1:10810 -o BTC-2025-$m.zip "https://data.binance.vision/data/futures/um/monthly/fundingRate/BTCUSDT/BTCUSDT-fundingRate-2025-$m.zip"
done
for f in *.zip; do unzip -o -q "$f" 2>/dev/null; done
ls *.csv | wc -l
head -3 $(ls *.csv | head -1)
