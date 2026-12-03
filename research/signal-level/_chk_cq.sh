#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research
../.venv/bin/python -B -m unittest discover -s tests 2>&1 | grep -E "^(Ran|OK|FAILED)"
ls -la research/coin-quality/img/
git log --oneline -1