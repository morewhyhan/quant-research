#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_fr_fee.py 2>&1|tail -5
grep -o "\"fee\":[^,]*" quant-research/data/private/cfg_bf200_M202501.json | head -3