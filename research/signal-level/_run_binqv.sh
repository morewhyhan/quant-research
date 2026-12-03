#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_bin_qv.py 2>&1 | tail -30
echo "BINQV_DONE $(date)"