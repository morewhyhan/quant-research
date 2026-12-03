#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
echo "== grep binance in private configs =="
grep -l '"name": "binance"' quant-research/data/private/*.json 2>/dev/null | head
echo "== any binance cfg =="
grep -l 'binance' quant-research/data/private/*.json 2>/dev/null | head
echo "== _mkcfg200.sh =="
cat quant-research/research/signal-level/_mkcfg200.sh
echo "== _run200.sh =="
cat quant-research/research/signal-level/_run200.sh