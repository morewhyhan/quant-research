#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_tail/futures
A=$(ls | wc -l)
sleep 90
B=$(ls | wc -l)
echo "A=$A B=$B delta=$((B-A))"
tail -2 /mnt/d/crypto-data/dl2026.log
