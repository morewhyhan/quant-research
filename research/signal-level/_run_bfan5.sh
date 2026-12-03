#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_bf_an3.py 2>&1 | grep -v -i warning | tail -45
echo "--- w100:"; tail -3 /mnt/d/crypto-data/bfw100.log