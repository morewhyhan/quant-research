#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
echo "== configs containing binance anywhere =="
grep -rl 'binance' --include=*.json quant-research/data/private user_data 2>/dev/null | head -20
echo "== ls user_data configs =="
ls user_data/*.json 2>/dev/null | head -20
echo "== sample cfg_20025_M01.json =="
cat quant-research/data/private/cfg_20025_M01.json