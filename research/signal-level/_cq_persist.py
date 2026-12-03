import pandas as pd, numpy as np
from scipy.stats import spearmanr, pearsonr
d=pd.read_feather("/mnt/d/crypto-data/coin_month_panel.ft")
d["month"]=pd.to_datetime(d.month,utc=True)
d["year"]=d.month.dt.year
# 1) year-to-year persistence (coin level, n>=20)
y=d.groupby(["coin","year"]).apply(lambda g: pd.Series({"n":g.n.sum(),"ev":(g.mean_net*g.n).sum()/g.n.sum()}),include_groups=False).reset_index()
p=y.pivot(index="coin",columns="year",values="ev").dropna()
n=y.pivot(index="coin",columns="year",values="n").dropna()
m=(n[2025]>=20)&(n[2026]>=20)
print("coins with >=20 signals both years:",m.sum())
print("corr(2025 EV, 2026 EV) = %.3f  (Spearman %.3f)"%(pearsonr(p.loc[m,2025],p.loc[m,2026])[0], spearmanr(p.loc[m,2025],p.loc[m,2026]).statistic))
print("2025 EV: mean %+.3f%% sd %.3f%% | 2026: mean %+.3f%% sd %.3f%%"%(
  p.loc[m,2025].mean()*100,p.loc[m,2025].std()*100,p.loc[m,2026].mean()*100,p.loc[m,2026].std()*100))
# 2) split-half within a year (odd vs even months)
def split_half(year):
    g=d[(d.year==year)&(d.n>=2)].copy()
    g["h"]=np.where(g.month.dt.month%2==1,"odd","even")
    a=g.groupby(["coin","h"]).apply(lambda x: pd.Series({"n":x.n.sum(),"ev":(x.mean_net*x.n).sum()/x.n.sum()}),include_groups=False).reset_index()
    t=a.pivot(index="coin",columns="h",values="ev").dropna(); nn=a.pivot(index="coin",columns="h",values="n").dropna()
    k=(nn["odd"]>=12)&(nn["even"]>=12)
    if k.sum()<10: return None
    r=pearsonr(t.loc[k,"odd"],t.loc[k,"even"])[0]
    return k.sum(), r, 2*r/(1+r)
for yr in (2025,2026):
    res=split_half(yr)
    if res: print("%d split-half: n=%d corr %.3f -> Spearman-Brown reliability %.3f"%(yr,res[0],res[1],res[2]))
# 3) noise vs signal: variance decomposition
for yr in (2025,2026):
    g=d[d.year==yr]
    obs=g.ev if "ev" in g else None
    ev=(g.mean_net*g.n).sum(); 
    obsvar=g.mean_net.var()
    noise=np.mean(4.0**2/ (g.n*100*100))*0  # placeholder
    print("%d: cross-coin var of monthly EV %.5f"%(yr,obsvar))
# 4) liquidity deciles
for yr in (2025,2026):
    g=d[d.year==yr].copy()
    if len(g)<50: continue
    g["dec"]=pd.qcut(g.qv30.rank(method="first"),5,labels=[1,2,3,4,5])
    t=g.groupby("dec",observed=True).apply(lambda x: pd.Series({"n":x.n.sum(),"ev":(x.mean_net*x.n).sum()/x.n.sum()}),include_groups=False)
    t["ev"]*=100
    print("\n%d liquidity quintiles (qv30, USDT/day):"%yr); print(t.round(3).to_string())
