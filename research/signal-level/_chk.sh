#!/bin/bash
cd /tmp/arb/spot
for s in BTCUSDT ETHUSDT SOLUSDT DOGEUSDT; do
  printf "%s: " "$s"
  for m in 01 02 03 04 05 06 07 08 09 10 11 12; do
    if [ -s "$s-1d-2025-$m.csv" ]; then printf "%s " "$m"; fi
  done
  echo
done
echo "--- fund csv: $(ls /tmp/arb/fund/*.csv 2>/dev/null | wc -l)"
cat /tmp/arb/fund.log 2>/dev/null
