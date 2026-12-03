#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
grep -rn "no leverage tiers" .venv/lib/python3.12/site-packages/freqtrade | head -5
echo "---- context ----"
grep -rn -A12 "no leverage tiers" .venv/lib/python3.12/site-packages/freqtrade/exchange/exchange.py | head -40
echo "---- load_leverage_tiers ----"
grep -n "def load_leverage_tiers" -A40 .venv/lib/python3.12/site-packages/freqtrade/exchange/exchange.py | head -60