#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research
../.venv/bin/python -B -m unittest discover -s tests 2>&1 | grep -E "^(Ran|OK|FAILED)"
git add -A
git -c user.name=research -c user.email=research@local commit -q -m "research: per-coin K-line comparison across exchanges (14 coins) + universe counterfactual" || echo "nothing to commit"
git push -q origin main && echo PUSHED
git log --oneline -1