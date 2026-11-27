#!/bin/bash
cd /tmp/arb/fund
for s in BTCUSDT ETHUSDT SOLUSDT DOGEUSDT; do
  printf "%s missing: " "$s"
  for m in 01 02 03 04 05 06 07 08 09 10 11 12; do
    if [ ! -s "$s-fundingRate-2025-$m.csv" ]; then printf "%s " "$m"; fi
  done
  echo
done
