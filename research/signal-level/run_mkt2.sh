#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
PY=/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python
for y in 2024 2025 2026; do
  echo "=== mkt $y $(date +%H:%M:%S)"
  PYTHONWARNINGS=ignore "$PY" market.py $y > /tmp/mkt$y.log 2>&1
  echo "exit=$?"
  tail -2 /tmp/mkt$y.log
done
echo "=== dataset"
PYTHONWARNINGS=ignore "$PY" dataset.py > /tmp/ds.log 2>&1
echo "exit=$?"
tail -12 /tmp/ds.log
echo ALLDONE
