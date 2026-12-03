import json, os, pandas as pd, numpy as np, time
T=json.load(open("/mnt/d/crypto-data/tiers.json"))
SRC="/mnt/d/crypto-data/binance-um-5m/futures"
OUT="/mnt/d/crypto-data/tq"
Q={"2025":[("Q1","20250101","20250401"),("Q2","20250401","20250701"),("Q3","20250701","20251001"),("Q4","20251001","20260101")],
   "2026":[("Q1","20260101","20260401"),("Q2","20260401","20260701"),("Q3","20260701","20261001"),("Q4","20261001","20261101")]}
# plan: symbol -> [(dir, start, end)]
plan={}
for y, tiers in T.items():
    for tn, info in tiers.items():
        univ="%s%s"%(y,tn)
        for qn, s, e in Q[y]:
            d="%s/%s%s"%(OUT,univ,qn)
            for sym in info["members"]:
                plan.setdefault(sym,[]).append((d, pd.Timestamp(s, tz="UTC"), pd.Timestamp(e, tz="UTC")))
print("symbols to write:", len(plan), "total outputs:", sum(len(v) for v in plan.values()))
n=0; t0=time.time(); miss=0
for sym, jobs in plan.items():
    f="%s/%s_USDT_USDT-5m-futures.feather"%(SRC,sym)
    if not os.path.exists(f):
        miss+=1; continue
    df=pd.read_feather(f)
    dcol="date" if "date" in df.columns else df.columns[0]
    d=pd.to_datetime(df[dcol])
    if d.dt.tz is None: d=d.dt.tz_localize("UTC")
    df=df.assign(_d=d)
    for outdir, s, e in jobs:
        os.makedirs(outdir+"/futures", exist_ok=True)
        sub=df[(df._d>=s-pd.Timedelta(days=5))&(df._d<=e+pd.Timedelta(days=3))].drop(columns=["_d"])
        if len(sub)==0: continue
        sub.reset_index(drop=True).to_feather("%s/futures/%s_USDT_USDT-5m-futures.feather"%(outdir,sym))
    n+=1
    if n%100==0: print(n, "files done, %.0fs"%(time.time()-t0), flush=True)
print("done symbols", n, "missing", miss, "%.0fs"%(time.time()-t0))
