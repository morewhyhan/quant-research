
import zipfile,json,glob,numpy as np,pandas as pd
z=sorted(glob.glob("/mnt/d/crypto-data/bt_fin_2025-*.zip"))[-1]
f=zipfile.ZipFile(z)
d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
def ft(o):
    if isinstance(o,dict):
        if "trades" in o and isinstance(o["trades"],list): return o["trades"]
        for v in o.values():
            x=ft(v)
            if x: return x
    return None
t=pd.DataFrame(ft(d)).sort_values("close_date").reset_index(drop=True)
print("trades",len(t),"total %",round((t.profit_ratio*100).sum(),1))
eq=1000.0; expo=[]; rr=[]
for _,r in t.iterrows():
    expo.append(r.stake_amount/eq); rr.append(r.profit_ratio); eq+=r.stake_amount*r.profit_ratio
expo=np.array(expo); rr=np.array(rr)
print("avg exposure %.3f  max %.3f  mean r %.4f"%(expo.mean(),expo.max(),rr.mean()))
rng=np.random.default_rng(7)
def sim(S,N=1000,paths=2000):
    scale=S/0.40
    mdds=[];rets=[]
    for _ in range(paths):
        i=rng.integers(0,len(rr),N)
        e=expo[i]*scale; r=rr[i]
        v=np.cumprod(1+e*r)
        peak=np.maximum.accumulate(v)
        mdds.append(float(np.max(1-v/peak))); rets.append(float(v[-1]))
    m=np.array(mdds); r_=np.array(rets)
    return (np.median(m)*100,np.percentile(m,90)*100,(m>0.5).mean()*100,(np.median(r_)-1)*100)
print("%5s %10s %10s %10s %12s"%("S","DD中位","DD90","P(>50%)","收益中位"))
for S in (0.15,0.20,0.25,0.30,0.40,0.50):
    a=sim(S)
    print("%4.0f%% %9.1f%% %9.1f%% %9.1f%% %11.0f%%"%(S*100,*a))
