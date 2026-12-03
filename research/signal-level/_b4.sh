#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
echo "== head of cfg_20025_M01.json =="
head -40 quant-research/data/private/cfg_20025_M01.json
echo "== scripts mentioning binance backtesting =="
grep -rln 'binance' quant-research/research/signal-level/*.sh quant-research/research/signal-level/*.py 2>/dev/null | head -20
echo "== json files with \"name\": \"binance\" =="
grep -rl '"name": *"binance"' --include=*.json . 2>/dev/null | grep -v node_modules | head -20