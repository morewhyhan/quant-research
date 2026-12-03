#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/github-quant-graph/gen_md.py
sed -n '/三点五/,/^## 四/p' quant-research/research/github-quant-graph/report.md | head -20
grep -c "" quant-research/research/github-quant-graph/report.md