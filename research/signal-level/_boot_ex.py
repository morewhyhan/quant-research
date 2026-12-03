import glob, json, os, zipfile, pandas as pd, numpy as np
def load(base, seg_filter=None):
    rows=[]
    for seg in sorted(os.listdir(base)):
        if seg_filter and not seg_filter(seg): continue
        zs=sorted(glob.glob(os.path.join(base,seg,"*.zip")))
        with zipfile.ZipFile(zs[-1]) as f:
            d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
        df=pd.DataFrame(list(d["strategy"].values())[0]["trades"]); rows.append(df)
    t=pd.concat(rows,ignore_index=True); t["pnl"]=t.stake_amount*t.profit_ratio
    return t
b=load("/mnt/d/crypto-data/bt_b200"); o=load("/mnt/d/crypto-data/bt_fx200", lambda s:s.startswith("y25"))
rng=np.random.default_rng(7)
def boot(src,n,k=4000):
    x=src.pnl.values
    s=np.array([rng.choice(x,size=n,replace=True).sum() for _ in range(k)])
    return s
sb=boot(b,926); so=boot(o,1934)
print("BN 1,934 trades: mean pnl %.3f sd %.2f | total %.1f"%(b.pnl.mean(),b.pnl.std(),b.pnl.sum()))
print("OKX 926 trades: mean pnl %.3f sd %.2f | total %.1f"%(o.pnl.mean(),o.pnl.std(),o.pnl.sum()))
print("\nresample BN's own distribution to 926 trades: median %.0f, 5-95%% [%.0f, %.0f], P(>=1141)=%.3f"%(
  np.median(sb),np.percentile(sb,5),np.percentile(sb,95),(sb>=1140.6).mean()))
print("resample OKX distribution to 1934 trades: median %.0f, 5-95%% [%.0f, %.0f], P(<=548)=%.3f"%(
  np.median(so),np.percentile(so,5),np.percentile(so,95),(so<=547.9).mean()))
# per-trade mean difference significance
se=np.sqrt(b.pnl.var()/len(b)+o.pnl.var()/len(o))
print("\nper-trade mean diff %.3f USDT, se %.3f, t=%.2f"%(o.pnl.mean()-b.pnl.mean(), se, (o.pnl.mean()-b.pnl.mean())/se))
