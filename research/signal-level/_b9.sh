#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_bin_pool.py 2>&1 | tail -20
.venv/bin/python quant-research/research/signal-level/_bin_cfg.py 2>&1 | tail -14