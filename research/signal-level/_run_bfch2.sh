#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_bf_chart.py 2>&1 | grep -v -i "findfont\|warning" | tail -14