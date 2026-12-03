#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research
git add -A research/binance-full-history research/README.md research/signal-level 2>&1 | tail -2
git -c user.name="dsh" -c user.email="dsh@local" commit -q -m "research: binance full history 2020-2026 (monthly rolling top-200, fixed 200)" 2>&1 | tail -3
git push -q origin main 2>&1 | tail -3; echo PUSH_RC=$?
git log --oneline -1