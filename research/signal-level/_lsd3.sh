#!/bin/bash
ls -1 /mnt/d/crypto-data/sigval | sed 's/_[0-9]*\.ft$//' | sort -u | head -40
echo "--- count"; ls -1 /mnt/d/crypto-data/sigval | wc -l