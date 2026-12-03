#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata
FT=.venv/bin/freqtrade
SP=quant-research/strategies/e0v1e/v26-2x2
C=quant-research/data/private
O=/mnt/d/crypto-data/bt_bhist_w100
D=/mnt/d/crypto-data/bmfull
PY=.venv/bin/python
L=/mnt/d/crypto-data/bfw100.log
$PY quant-research/research/signal-level/_bf_w100.py 2>&1 | tail -3 | tee -a $L
mkdir -p $O
for m in 202501 202502 202503 202504 202505 202506 202507 202508 202509 202510 202511 202512; do
  y=${m:0:4}; mm=${m:4:2}
  ny=$(date -d "$y-$mm-01 +1 month" +%Y%m%d)
  ok=0
  for try in 1 2 3; do
    mkdir -p $O/M$m
    $FT backtesting --config $C/cfg_bf100_M$m.json --strategy E0V1E64_V26_FIXED200 --strategy-path $SP --datadir $D/M$m --timerange ${m}01-$ny --backtest-directory $O/M$m --logfile /tmp/bfw_${m}.log --cache none --export trades >/dev/null 2>&1
    rc=$?
    if [ $rc -eq 0 ]; then ok=1; break; fi
    sleep 15
  done
  echo "### w100 M$m ok=$ok $(date +%H:%M:%S)" | tee -a $L
done
$PY - <<'EOF' 2>&1 | tee -a $L
import glob, os, zipfile, json, pandas as pd
frames=[]
for d in sorted(glob.glob("/mnt/d/crypto-data/bt_bhist_w100/M*")):
    zs=sorted(glob.glob(d+"/backtest-result-*.zip"), key=os.path.getmtime)
    if not zs: print("miss",d); continue
    z=zipfile.ZipFile(zs[-1]); n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x and "meta" not in x][0]
    j=json.loads(z.read(n)); st=j["strategy"][list(j["strategy"])[0]]; fames=None
    frames.append(pd.DataFrame(st["trades"]))
t=pd.concat(frames, ignore_index=True); t["close_date"]=pd.to_datetime(t.close_date, utc=True); t=t.sort_values("close_date")
eq=1000+t.profit_abs.cumsum()
print("W100 2025: n=%d final=%.0f ret=%+.1f%% dd=%.1f%% ev=%+.3f%% win=%.1f%% coins=%d" % (
  len(t), eq.iloc[-1], (eq.iloc[-1]/1000-1)*100, (eq/eq.cummax()-1).min()*100,
  t.profit_ratio.mean()*100, (t.profit_abs>0).mean()*100, t.pair.nunique()))
EOF
echo "BFW100_DONE $(date)" | tee -a $L
