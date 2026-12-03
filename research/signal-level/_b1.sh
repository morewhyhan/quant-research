#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
echo "== binance data dir =="
ls /mnt/d/crypto-data/binance-um-5m/futures | head -3
ls /mnt/d/crypto-data/binance-um-5m/futures | wc -l
du -sh /mnt/d/crypto-data/binance-um-5m/futures
echo "== existing binance configs =="
ls quant-research/data/private/ | grep -iE "bin|cfg_" | head -40
echo "== user_data/data dirs =="
ls user_data/data/ | head -30