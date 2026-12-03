#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph
/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python crawl.py --stage repos --layer 1 2>&1 | tail -25
echo "--- repos:"; wc -l data/repos.jsonl; echo "--- profiles:"; wc -l data/users_prof.jsonl