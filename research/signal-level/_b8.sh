#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
ls -la _bin_pool.py _bin_slice.py _bin_cfg.py _run_b200.sh 2>&1 | awk '{print $5, $9}'
echo "== qv csv =="
ls -la /mnt/d/crypto-data/bin_monthly_qv.csv 2>&1
wc -l /mnt/d/crypto-data/bin_monthly_qv.csv 2>/dev/null