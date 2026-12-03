import pandas as pd, numpy as np
from scipy.stats import spearmanr
rev=pd.read_feather("/mnt/d/crypto-data/coin_rev.ft")
s=[]
for fn in ["path_okx_2025_sig","path_okx_2026_sig"]:
    d=pd.read_feather(f"/mnt/d/crypto-data/sigval/{fn}.ft"); d["entry_time"]=pd.to_datetime(d.entry_time,utc=True); s.append(d)
s=pd.concat(s,ignore_index=True); s["coin"]=s.pair.str.replace("/USDT:USDT","",regex=False)
s["month"]=s.entry_time.dt.strftime("%Y-%m-01"); s["year"]=s.entry_time.dt.year
d=s.merge(rev,on=["coin","month"],how="inner")
print("joined",len(d),"coins",d.coin.nunique())
for c in ["rev1","rev4","spike_vol","n_ev"]:
    print("\n== %s"%c)
    for yr in (2025,2026):
        g=d[d.year==yr][[c,"net"]].dropna()
        if len(g)<100: continue
        g=g.copy(); g["q"]=pd.qcut(g[c].rank(method="first"),5,labels=[1,2,3,4,5])
        t=g.groupby("q",observed=True).net.agg(["mean","size"])
        print("  %d n=%d IC %+.3f | %s"%(yr,len(g),spearmanr(g[c],g.net).statistic,
              " ".join("Q%d %+.3f"%(i,t.loc[i,"mean"]*100) for i in [1,2,3,4,5])))
# cross-sectional monthly IC
for c in ["rev1","rev4"]:
    print("\nmonthly cross-sectional IC of",c)
    for yr in (2025,2026):
        ics=[]
        for m,g in rev[rev.month.str.startswith(str(yr))].groupby("month"):
            mm=s[s.month==m].groupby("coin").net.mean()
            j=g.set_index("coin")[c].to_frame().join(mm,how="inner").dropna()
            if len(j)>=20: ics.append(spearmanr(j[c],j.net).statistic)
        ics=np.array(ics)
        print("  %d months %d  IC mean %+.3f  t %+.2f  pos %d/%d"%(yr,len(ics),ics.mean(),ics.mean()/ics.std()*np.sqrt(len(ics)),(ics>0).sum(),len(ics)))
