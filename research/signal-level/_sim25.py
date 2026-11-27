
import zipfile,json,glob
import numpy as np,pandas as pd
def load(z):
    f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    def ft(o):
        if isinstance(o,dict):
            if "trades" in o and isinstance(o["trades"],list): return o["trades"]
            for v in o.values():
                x=ft(v)
                if x: return x
    return pd.DataFrame(ft(d))
def prep(z,f_nom=0.20,start=1000.0):
    t=load(z).sort_values("close_date").reset_index(drop=True)
    eq=start+np.concatenate([[0],np.cumsum(t.profit_abs.values)[:-1]])
    t["mult"]=(t.stake_amount.values/eq)/f_nom
    return t
z=sorted(glob.glob("/mnt/d/crypto-data/bt_2025_f20/*.zip"))[-1]
T25=prep(z)
D25=pd.read_feather("/mnt/d/crypto-data/bt_month/dyn_trades.feather")
print("2025 n",len(T25),"2026 n",len(D25))
def sim(T,f):
    eq=1000.0; p=[]
    for r,m in zip(T.profit_ratio.values,T["mult"].values):
        e=min(f*m,0.60); eq*= (1+r*e); p.append(eq)
    p=np.array(p); return eq,(1-p/np.maximum.accumulate(p)).max(),np.mean(np.minimum(f*T["mult"].values,0.60))
print("\nf     2025收益  2025回撤 均敞口 | 2026收益 2026回撤 均敞口")
for f in (0.05,0.08,0.10,0.12,0.15,0.20,0.25,0.30,0.40):
    a,da,ea=sim(T25,f); b,db,eb=sim(D25,f)
    print("%.2f  %8.0f%% %7.0f%% %5.0f%% | %7.0f%% %7.0f%% %5.0f%%"%(f,(a/1000-1)*100,da*100,ea*100,(b/1000-1)*100,db*100,eb*100))
T25.to_feather("/mnt/d/crypto-data/bt_2025_f20/trades.feather")
