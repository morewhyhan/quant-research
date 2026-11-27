#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
PY=/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python
PYTHONWARNINGS=ignore "$PY" cut_sweep.py 2025 2026 > /tmp/cut.log 2>&1
echo "exit=$?"
tail -20 /tmp/cut.log
