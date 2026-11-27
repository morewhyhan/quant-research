#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
PY=/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python
for y in 2025 2026; do
  echo "=== $y $(date +%H:%M:%S)"
  "$PY" features.py $y > /tmp/feat$y.log 2>&1
  echo "exit=$?"
  tail -3 /tmp/feat$y.log
done
echo ALLDONE
