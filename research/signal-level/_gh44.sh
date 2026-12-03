#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/github-quant-graph/gen_md.py
sed -n '/三点五/,/### 策略仓库/p' quant-research/research/github-quant-graph/report.md | head -12
cd quant-research && ../.venv/bin/python -B -m unittest discover -s tests 2>&1 | tail -3