#!/bin/bash
cd /tmp/arb/spot
for pair in "BTCUSDT 04" "BTCUSDT 07" "SOLUSDT 04" "SOLUSDT 07" "SOLUSDT 12" "DOGEUSDT 05" "DOGEUSDT 10" "DOGEUSDT 11"; do
  set -- $pair; s=$1; m=$2
  for i in 1 2 3 4; do
    curl -s -m 70 -x http://127.0.0.1:10810 -o "$s-1d-2025-$m.zip" "https://data.binance.vision/data/spot/monthly/klines/$s/1d/$s-1d-2025-$m.zip"
    sz=$(stat -c%s "$s-1d-2025-$m.zip" 2>/dev/null || echo 0)
    if [ "$sz" -gt 1000 ]; then unzip -o -q "$s-1d-2025-$m.zip"; break; fi
  done
  echo "$s $m -> $(stat -c%s "$s-1d-2025-$m.zip" 2>/dev/null)"
done
echo "csv total: $(ls *.csv | wc -l)"
