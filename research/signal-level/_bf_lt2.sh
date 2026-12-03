#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
sed -n 395,425p .venv/lib/python3.12/site-packages/freqtrade/optimize/backtesting.py
echo "---- cached tiers ----"
grep -n "def load_cached_leverage_tiers" -A25 .venv/lib/python3.12/site-packages/freqtrade/exchange/exchange.py | head -35
ls user_data/*.json 2>/dev/null | head