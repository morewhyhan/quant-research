#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata
PY=.venv/bin/python
$PY quant-research/research/signal-level/_bf_cfg.py 2>&1 | tail -2
grep -c uses_leverage quant-research/data/private/cfg_bf200_M202307.json
rm -rf /tmp/bt_cmp; mkdir -p /tmp/bt_cmp
.venv/bin/freqtrade backtesting --config quant-research/data/private/cfg_bf200_M202401.json --strategy E0V1E64_V26_FIXED200 --strategy-path quant-research/strategies/e0v1e/v26-2x2 --datadir /mnt/d/crypto-data/bmfull/M202401 --timerange 20240101-20240201 --backtest-directory /tmp/bt_cmp --logfile /tmp/bt_cmp.log --cache none --export trades 2>&1 | grep -E "Total profit %|Total/Daily|TOTAL" | tail -3
echo "== reference (tiers on) =="
$PY - <<'EOF'
import glob,zipfile,json,pandas as pd
z=sorted(glob.glob("/mnt/d/crypto-data/bt_bhist/M202401/backtest-result-*.zip"))[-1]
zf=zipfile.ZipFile(z); n=[x for x in zf.namelist() if x.endswith(".json") and "config" not in x and "meta" not in x][0]
j=json.loads(zf.read(n)); st=j["strategy"][list(j["strategy"])[0]]; t=pd.DataFrame(st["trades"])
print("ref n",len(t),"pnl %.2f"%t.profit_abs.sum())
z2=sorted(glob.glob("/tmp/bt_cmp/backtest-result-*.zip"))[-1]
zf2=zipfile.ZipFile(z2); n2=[x for x in zf2.namelist() if x.endswith(".json") and "config" not in x and "meta" not in x][0]
j2=json.loads(zf2.read(n2)); st2=j2["strategy"][list(j2["strategy"])[0]]; t2=pd.DataFrame(st2["trades"])
print("new n",len(t2),"pnl %.2f"%t2.profit_abs.sum())
print("same closes:", set(t.close_date)==set(t2.close_date))
EOF