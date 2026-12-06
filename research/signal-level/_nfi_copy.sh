#!/bin/bash
set -e
cd /mnt/c/Users/why/Desktop/ft_userdata
D=quant-research/strategies/nfi-v56
mkdir -p $D
cp quant-strategy-collection/strategies/NostalgiaForInfinityV56/NostalgiaForInfinityV56.py $D/
wc -l $D/NostalgiaForInfinityV56.py
