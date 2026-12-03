import pandas as pd, numpy as np
from scipy.stats import spearmanr
s=[]
for f in ["path_okx_2025_sig","path_okx_2026_sig"]:
    d=pd.read_feather(f"/mnt/d/crypto-data/sigval/{f}.ft")
    d["entry_time"]=pd.to_datetime(d.entry_time,utc=True); s.append(d)
s=pd.concat(s,ignore_index=True)
s["coin"]=s.pair.str.replace("/USDT:USDT","",regex=False)
s["month"]=s.entry_time.dt.strftime("%Y-%m-01")
f=pd.read_feather("/mnt/d/crypto-data/coin_feat.ft")
d=s.merge(f,on=["coin","month"],how="inner")
d["year"]=d.entry_time.dt.year
print("trades joined:",len(d),"coins",d.coin.nunique())
F=["qv30","qv_sd","vol30","ret30","dd30","rng30","amp30","spike30","age_days","beta_btc"]
for yr in (2025,2026):
    g=d[d.year==yr]
    print("\n=== %d (n=%d, EV %+.3f%%) ==="%(yr,len(g),g.net.mean()*100))
    for c in F:
        v=g[[c,"net"]].dropna()
        if len(v)<200: continue
        v=v.copy(); v["q"]=pd.qcut(v[c].rank(method="first"),5,labels=[1,2,3,4,5])
        t=v.groupby("q",observed=True).net.agg(["mean","size"])
        ic=spearmanr(v[c],v.net).statistic
        print("  %-9s IC %+.3f | Q1 %+.3f Q2 %+.3f Q3 %+.3f Q4 %+.3f Q5 %+.3f (n %d)"%(
            c,ic,t.loc[1,"mean"]*100,t.loc[2,"mean"]*100,t.loc[3,"mean"]*100,t.loc[4,"mean"]*100,t.loc[5,"mean"]*100,len(v)))
