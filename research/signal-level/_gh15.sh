#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph
/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python crawl.py --stage repos --layer 1 --threads 8 2>&1 | tail -40
wc -l data/repos.jsonl