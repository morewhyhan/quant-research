#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_fr_conc.py 2>&1 | tail -12
echo ---; tail -2 /tmp/fr_dl.log 2>/dev/null; ls -la /mnt/d/crypto-data/funding_all.parquet 2>/dev/null