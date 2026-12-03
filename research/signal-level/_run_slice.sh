#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_bin_slice.py 2>&1 | tail -40
echo "SLICE_SCRIPT_DONE $(date)"
du -sh /mnt/d/crypto-data/bm25