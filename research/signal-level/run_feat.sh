#!/bin/bash
set -e
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
PY=/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python
for y in 2024 2025 2026; do
  echo "=== $y $(date +%H:%M:%S)"
  "$PY" features.py $y 2>&1 | grep -v -i warning
done
echo ALLDONE
