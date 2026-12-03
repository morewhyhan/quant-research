import pandas as pd, numpy as np
s=[]
for fn in ["path_okx_2025_sig","path_okx_2026_sig"]:
    d=pd.read_feather(f"/mnt/d/crypto-data/sigval/{fn}.ft"); d["entry_time"]=pd.to_datetime(d.entry_time,utc=True); s.append(d)
s=pd.concat(s,ignore_index=True); s["year"]=s.entry_time.dt.year
print("atr_pct quantiles",s.atr_pct.quantile([.1,.25,.5,.75,.9]).round(4).to_dict())
b=[0,0.006,0.009,0.012,0.016,0.020,0.030,9]
s["ab"]=pd.cut(s.atr_pct,b)
for yr in (2025,2026):
    g=s[s.year==yr]; t=g.groupby("ab",observed=True).net.agg(["mean","size"])
    print("\n%d ATR bucket:"%yr)
    for i,r in t.iterrows(): print("  %-16s n=%5d EV %+.3f%%"%(str(i),r["size"],r["mean"]*100))
# minutes held vs EV
s["mb"]=pd.cut(s.minutes,[0,30,60,120,240,480,1440,99999])
for yr in (2025,2026):
    g=s[s.year==yr]; t=g.groupby("mb",observed=True).net.agg(["mean","size"])
    print("\n%d holding minutes:"%yr)
    for i,r in t.iterrows(): print("  %-12s n=%5d EV %+.3f%%"%(str(i),r["size"],r["mean"]*100))
