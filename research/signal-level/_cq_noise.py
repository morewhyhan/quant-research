import pandas as pd, numpy as np
from scipy.stats import pearsonr, spearmanr
s=[]
for f in ["path_okx_2025_sig","path_okx_2026_sig"]:
    d=pd.read_feather(f"/mnt/d/crypto-data/sigval/{f}.ft")
    d["entry_time"]=pd.to_datetime(d.entry_time,utc=True); s.append(d)
s=pd.concat(s,ignore_index=True)
s["coin"]=s.pair.str.replace("/USDT:USDT","",regex=False)
s["year"]=s.entry_time.dt.year
print("per-trade net: mean %+.3f%% sd %.3f%%"%(s.net.mean()*100,s.net.std()*100))
for yr in (2025,2026):
    g=s[s.year==yr]
    print(yr,"n",len(g),"mean %+.3f%% sd %.3f%%"%(g.net.mean()*100,g.net.std()*100))
# noise decomposition, coin level, n>=20
rows=[]
for yr in (2025,2026):
    g=s[s.year==yr].groupby("coin").agg(n=("net","size"),ev=("net","mean"),sd=("net","std"))
    g=g[g.n>=20]
    obs=g.ev.var()
    noise=(g.sd**2/g.n).mean()
    print("\n%d: coins %d, obs var of coin EV %.6f (sd %.3f%%), mean noise var %.6f (sd %.3f%%), implied true var %.6f (sd %.3f%%)"%(
        yr,len(g),obs,np.sqrt(obs)*100,noise,np.sqrt(noise)*100,max(obs-noise,0),np.sqrt(max(obs-noise,0))*100))
    print("   top5 EV:", ", ".join(f"{i} {r.ev*100:+.2f}% (n={int(r.n)})" for i,r in g.sort_values("ev",ascending=False).head(5).iterrows()))
    print("   bot5 EV:", ", ".join(f"{i} {r.ev*100:+.2f}% (n={int(r.n)})" for i,r in g.sort_values("ev").head(5).iterrows()))
# train/test selection: top-50 of 2025 -> 2026
g25=s[s.year==2025].groupby("coin").agg(n=("net","size"),ev=("net","mean"))
g26=s[s.year==2026].groupby("coin").agg(n=("net","size"),ev=("net","mean"))
j=g25.join(g26,lsuffix="_25",rsuffix="_26",how="inner")
j=j[(j.n_25>=10)&(j.n_26>=10)]
print("\ncoins both years n>=10:",len(j),"corr %.3f"%pearsonr(j.ev_25,j.ev_26)[0])
q=j.ev_25.rank(pct=True)
for lab,m in [("2025 top25%",q>=0.75),("2025 bottom25%",q<=0.25)]:
    print("  %s -> 2026 EV %+.3f%% (n coins %d, trades %d)"%(lab,j.loc[m,"ev_26"].mean()*100,m.sum(),j.loc[m,"n_26"].sum()))
