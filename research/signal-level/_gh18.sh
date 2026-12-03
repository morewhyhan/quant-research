#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph
/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python crawl.py --stage expand --layer 1 --threads 6 2>&1 | tail -30
wc -l data/users.jsonl data/edges.jsonl