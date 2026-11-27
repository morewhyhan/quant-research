
import zipfile,json,glob
import numpy as np,pandas as pd
QS=["Q1","Q2","Q3","Q4"]
def load(z):
    f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    def ft(o):
        if isinstance(o,dict):
            if "trades" in o and isinstance(o["trades"],list): return o["trades"]
            for v in o.values():
                x=ft(v)
                if x: return x
    return pd.DataFrame(ft(d))
def series(root,w0):
    R=[];M=[]
    for q in QS:
        zs=sorted(glob.glob(f"{root}/{q}/*.zip"))
        if not zs: continue
        t=load(zs[-1]).sort_values("close_date").reset_index(drop=True)
        eqb=w0+np.concatenate([[0],np.cumsum(t.profit_abs.values)[:-1]])
        R.append(t.profit_ratio.values); M.append((t.stake_amount.values/eqb)/0.20)
    return np.concatenate(R),np.concatenate(M)
rng=np.random.default_rng(7); P=2000
for name,root,w0 in (("live(现役200)","/mnt/d/crypto-data/bt_livepool_q",288.74),("clean(2025前200)","/mnt/d/crypto-data/bt_q_f20",1000.0)):
    R,M=series(root,w0); N=len(R); print("==",name,"n",N)
    for f in (0.15,0.20,0.30,0.40):
        r=R*np.minimum(f*M,0.60)
        idx=rng.integers(0,N,size=(P,N))
        eq=np.concatenate([np.ones((P,1)),np.cumprod(1+r[idx],axis=1)],axis=1)
        peak=np.maximum.accumulate(eq,axis=1); dd=(1-eq/peak).max(axis=1)
        print("  f=%.2f 年末中位 %.2f  p10 %.2f  p90 %.2f  DD中位 %.0f%%  DD90 %.0f%%  腰斩 %.1f%%  亏损 %.1f%%"%(
            f,np.median(eq[:,-1]),np.percentile(eq[:,-1],10),np.percentile(eq[:,-1],90),
            np.median(dd)*100,np.percentile(dd,90)*100,(eq[:,-1]<0.5).mean()*100,(eq[:,-1]<1).mean()*100))
