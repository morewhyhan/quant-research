#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
export HTTP_PROXY=http://127.0.0.1:10810 HTTPS_PROXY=http://127.0.0.1:10810
.venv/bin/python quant-research/research/signal-level/_probe_bin.py 2>&1 | tail -8