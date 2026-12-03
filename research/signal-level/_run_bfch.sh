#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_bf_an2.py 2>&1 | grep -i "SAVED2\|Error" | tail -3
.venv/bin/python quant-research/research/signal-level/_bf_chart.py 2>&1 | grep -v -i warning | tail -15