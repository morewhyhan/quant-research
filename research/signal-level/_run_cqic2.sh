#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_run_cqic.sh 2>/dev/null || .venv/bin/python quant-research/research/signal-level/_cq_ic.py 2>&1 | tail -40