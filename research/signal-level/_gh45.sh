#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research
git add -A
git -c user.name=why -c user.email=why@local commit -q -m "research(github-graph): code-level count of strategy and factor repos" || true
git log --oneline -1
git push -q origin main && echo PUSHED
git status --short | head