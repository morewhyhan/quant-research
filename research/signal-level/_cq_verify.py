import pandas as pd, numpy as np
from scipy.stats import pearsonr, spearmanr
s=[]
for fn in ["path_okx_2025_sig","path_okx_2026_sig"]:
    d=pd.read_feather(f"/mnt/d/crypto-data/sigval/{fn}.ft"); d["entry_time"]=pd.to_datetime(d.entry_time,utc=True); s.append(d)
s=pd.concat(s,ignore_index=True); s["coin"]=s.pair.str.replace("/USDT:USDT","",regex=False); s["year"]=s.entry_time.dt.year
g=s.groupby(["coin","year"]).agg(n=("net","size"),ev=("net","mean"))
p=g.unstack("year")
for th in (10,20,30):
    m=(p[("n",2025)]>=th)&(p[("n",2026)]>=th)
    a=p.loc[m,("ev",2025)]; b=p.loc[m,("ev",2026)]
    print("n>=%d both: coins %d  pearson %.3f  spearman %.3f"%(th,m.sum(),pearsonr(a,b)[0],spearmanr(a,b).statistic))
# within 2025 split-half with n>=12 each half
d25=s[s.year==2025].copy(); d25["h"]=np.where(d25.entry_time.dt.month%2==1,"odd","even")
a=d25.groupby(["coin","h"]).agg(n=("net","size"),ev=("net","mean")).unstack("h")
k=(a[("n","odd")]>=12)&(a[("n","even")]>=12)
r=pearsonr(a.loc[k,("ev","odd")],a.loc[k,("ev","even")])[0]
print("2025 split-half: coins %d  r %.3f  SB %.3f"%(k.sum(),r,2*r/(1+r)))
for yr in (2025,2026):
    x=s[s.year==yr].groupby("coin").agg(n=("net","size"),sd=("net","std"),ev=("net","mean"))
    x=x[x.n>=20]
    obs=x.ev.var(); noise=(x.sd**2/x.n).mean()
    print("%d: coins %d obs_sd %.3fpp noise_sd %.3fpp noise_share_of_var %.0f%% true_sd %.3fpp"%(yr,len(x),np.sqrt(obs)*100,np.sqrt(noise)*100,noise/obs*100,np.sqrt(max(obs-noise,0))*100))
