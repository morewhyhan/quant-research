#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_bf_an3.py 2>&1 | grep -v -i warning | head -22