#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_fr_ex.py 2>&1 | tail -40
echo ---; ls -la /mnt/d/crypto-data/funding_all.parquet 2>/dev/null || echo "funding still downloading"