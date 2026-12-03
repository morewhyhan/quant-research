import pandas as pd, numpy as np
s=[]
for f in ["path_okx_2025_sig","path_okx_2026_sig"]:
    d=pd.read_feather(f"/mnt/d/crypto-data/sigval/{f}.ft"); d["entry_time"]=pd.to_datetime(d.entry_time,utc=True); s.append(d)
s=pd.concat(s,ignore_index=True); s["coin"]=s.pair.str.replace("/USDT:USDT","",regex=False)
s["month"]=s.entry_time.dt.strftime("%Y-%m-01")
f=pd.read_feather("/mnt/d/crypto-data/coin_feat.ft")
d=s.merge(f,on=["coin","month"],how="inner"); d["year"]=d.entry_time.dt.year
bins=[0,30,60,90,120,180,365,9999]
d["age_b"]=pd.cut(d.age_days,bins,right=False)
for yr in (2025,2026):
    g=d[d.year==yr]
    t=g.groupby("age_b",observed=True).net.agg(["mean","size","sum"])
    print("\n%d age buckets:"%yr)
    for i,r in t.iterrows():
        print("  %-9s n=%5d  EV %+.3f%%  total %+8.1f"%(str(i),r["size"],r["mean"]*100,r["sum"]))
# also liquidity absolute buckets (USDT/day)
d["qv_b"]=pd.cut(d.qv30,[0,3e6,1e7,3e7,1e8,3e8,1e12])
for yr in (2025,2026):
    g=d[d.year==yr]
    t=g.groupby("qv_b",observed=True).net.agg(["mean","size"])
    print("\n%d qv30 buckets (USDT/day):"%yr)
    for i,r in t.iterrows():
        print("  %-16s n=%5d  EV %+.3f%%"%(str(i),r["size"],r["mean"]*100))
