import pandas as pd, numpy as np
from scipy.stats import spearmanr
feat=pd.read_feather("/mnt/d/crypto-data/coin_feat.ft")
sig=[]
for f in ["path_okx_2025_sig","path_okx_2026_sig"]:
    d=pd.read_feather(f"/mnt/d/crypto-data/sigval/{f}.ft")
    d["entry_time"]=pd.to_datetime(d.entry_time,utc=True)
    sig.append(d)
s=pd.concat(sig,ignore_index=True)
s["coin"]=s.pair.str.replace("/USDT:USDT","",regex=False)
s["month"]=s.entry_time.dt.strftime("%Y-%m-01")
print("signals",len(s),s.entry_time.min(),s.entry_time.max(),"coins",s.coin.nunique())
out=s.groupby(["coin","month"]).agg(n=("net","size"),mean_net=("net","mean"),tot_net=("net","sum")).reset_index()
print("coin-months",len(out), "median n", out.n.median())
d=feat.merge(out,on=["coin","month"],how="inner")
print("joined",len(d))
d=d[d.n>=3]
print("with n>=3",len(d))
d.to_feather("/mnt/d/crypto-data/coin_month_panel.ft")
F=["qv30","qv_sd","vol30","ret30","dd30","rng30","amp30","spike30","age_days","beta_btc","px"]
def ic_table(x,label):
    r=[]
    for m,g in x.groupby("month"):
        if len(g)<20: continue
        row={"month":m,"n":len(g)}
        for f in F:
            v=g[[f,"mean_net"]].dropna()
            row[f]=spearmanr(v[f],v.mean_net).statistic if len(v)>=20 else np.nan
        r.append(row)
    t=pd.DataFrame(r)
    print("\n==",label,"months",len(t))
    for f in F:
        col=t[f].dropna()
        if len(col)<3: continue
        print("  %-9s IC mean %+.3f  sd %.3f  IR %+.2f  t %+.2f  pos %d/%d"%(
            f,col.mean(),col.std(),col.mean()/col.std()*np.sqrt(len(col)),col.mean()/col.std()*np.sqrt(len(col)),
            (col>0).sum(),len(col)))
    return t
ic_table(d[d.month<"2026-01-01"],"2025 (in-sample)")
ic_table(d[d.month>="2026-01-01"],"2026 (out-of-sample)")
