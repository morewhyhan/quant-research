#!/bin/bash
cd /mnt/d/crypto-data/bt_bhist
tot=0; ok=0; miss=""
for d in M*; do tot=$((tot+1)); if ls $d/backtest-result-*.zip >/dev/null 2>&1; then ok=$((ok+1)); else miss="$miss ${d#M}"; fi; done
echo "dirs=$tot withzip=$ok"; echo "missing:$miss"
echo "== 202307 log head =="; grep -E "ERROR" /tmp/bf_202307.log | head -3