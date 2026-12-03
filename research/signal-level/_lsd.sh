#!/bin/bash
ls -1 /mnt/d/crypto-data/ | head -60
echo "--- signal-ish"
ls -1d /mnt/d/crypto-data/*sig* /mnt/d/crypto-data/*lab* 2>/dev/null
echo "--- csv in crypto-data (top level)"
ls -1 /mnt/d/crypto-data/*.csv 2>/dev/null | head -20