import pandas as pd, numpy as np, json
feat=pd.read_feather("/mnt/d/crypto-data/coin_feat2.ft")
s=[]
for fn in ["path_okx_2025_sig","path_okx_2026_sig"]:
    x=pd.read_feather(f"/mnt/d/crypto-data/sigval/{fn}.ft"); x["entry_time"]=pd.to_datetime(x.entry_time,utc=True); s.append(x)
s=pd.concat(s,ignore_index=True); s["coin"]=s.pair.str.replace("/USDT:USDT","",regex=False)
s["month"]=s.entry_time.dt.strftime("%Y-%m-01"); s["year"]=s.entry_time.dt.year
d=s.merge(feat,on=["coin","month"],how="inner")
for yr in (2025,2026):
    g=d[d.year==yr].copy()
    g["b"]=pd.cut(g.qv30,[0,3e6,1e7,3e7,1e8,3e8,1e12],labels=["<300万","300-1000万","1000-3000万","3000万-1亿","1-3亿",">3亿"])
    t=g.groupby("b",observed=True).net.agg(["mean","size"])
    print("\n%d liquidity (n=%d):"%(yr,len(g)))
    for i,r in t.iterrows(): print("  %-12s n=%5d EV %+.3f%%"%(str(i),r["size"],r["mean"]*100))
    t2=g.groupby("b",observed=True).apply(lambda x:(x.net>0).mean(),include_groups=False)*100
    print("  winrate:", " ".join("%.0f%%"%v for v in t2.values))
