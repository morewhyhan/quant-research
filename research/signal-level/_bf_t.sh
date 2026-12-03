#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python quant-research/research/signal-level/_bf_qv.py 5 /tmp/qv_test.csv 2>&1 | tail -4
head -4 /tmp/qv_test.csv; wc -l /tmp/qv_test.csv