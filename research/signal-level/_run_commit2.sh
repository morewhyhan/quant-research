#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research
git add -A research/binance-full-history/report.md research/signal-level/_bf_an5.py 2>&1|tail -1
git -c user.name="dsh" -c user.email="dsh@local" commit -q -m "research: add per-year return columns (restart vs continuous) to binance full history" 2>&1|tail -2
git push -q origin main 2>&1|tail -2; echo PUSH=$?
git log --oneline -1