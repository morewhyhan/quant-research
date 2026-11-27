#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
PY=/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python
S=/mnt/d/crypto-data/sigval
"$PY" stats.py "$S/sig_okx_2024_ind.ft" "$S/sig_okx_2025_ind_v3.ft" "$S/sig_okx_2026_ind.ft" "$S/ctrl_okx_2024.ft" "$S/ctrl_okx_2025_v3.ft" "$S/ctrl_okx_2026.ft" --json "$S/stats_okx_only.json" 2>&1 | tail -40
