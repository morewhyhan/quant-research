#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_width_res.py 2>&1 | tail -20
.venv/bin/python quant-research/research/signal-level/_width_chart.py 2>&1 | tail -5