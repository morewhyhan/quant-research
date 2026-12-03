#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph
/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python crawl.py --stage seed 2>&1 | tail -20
echo "--- users:"; wc -l data/users.jsonl 2>/dev/null
echo "--- sample:"; head -2 data/users.jsonl 2>/dev/null