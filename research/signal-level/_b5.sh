#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private
ls *.json | tr '\n' ' '
echo
echo "== binance in any of them =="
for f in *.json; do if grep -q '"name": *"binance"' "$f"; then echo "$f"; fi; done