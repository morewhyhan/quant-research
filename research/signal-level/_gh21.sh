#!/bin/bash
pkill -f "crawl.py --stage" ; sleep 2; pgrep -af crawl.py | head -5; echo "---"
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph
grep -c '"n": 0' data/edges.jsonl || true