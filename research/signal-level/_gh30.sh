#!/bin/bash
set -e
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research
git add -A research/github-quant-graph research/README.md .gitignore tests/test_repository.py 2>&1 | tail -3
git status --short | head -20
git -c user.name=agent -c user.email=agent@local commit -q -m "research: GitHub quant graph from davidzr/freqtrade-strategies (3 layers, forks only)" 2>&1 | tail -5
git log --oneline -1
git push -q origin main 2>&1 | tail -3; echo push_rc=$?