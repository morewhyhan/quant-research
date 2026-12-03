#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph
PY=/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python
LOG=data/crawl.log
$PY /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level/_gh22.py >> $LOG 2>&1
run(){ echo "=== $* $(date -u +%FT%TZ)" >> $LOG; $PY crawl.py "$@" >> $LOG 2>&1; echo "=== rc=$? $*" >> $LOG; }
run --stage repos --layer 2 --threads 6
run --stage profiles --layer 1 --threads 6
run --stage expand --layer 2 --threads 4
run --stage repos --layer 3 --threads 6
run --stage profiles --layer 2 --threads 6
run --stage readme --layer 1 --threads 6
run --stage readme --layer 2 --threads 6
run --stage readme --layer 3 --threads 6
$PY gen_md.py >> $LOG 2>&1
echo "=== ALL DONE $(date -u +%FT%TZ)" >> $LOG