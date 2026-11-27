import pandas as pd, numpy as np
t=pd.concat([pd.read_pickle("/tmp/pp_2025.pkl"),pd.read_pickle("/tmp/pp_2026.pkl")],ignore_index=True)
pr=t.profit_ratio.values.astype(float); mu=t.mult.values.astype(float); n=len(t)
def run(seq,k,cap):
    eq=1000.0; base=k*1000.0; out=np.empty(len(seq))
    for i,j in enumerate(seq):
        s=min(base*mu[j], eq*0.99)
        if cap: s=min(s, eq*cap)
        eq+=s*pr[j]; out[i]=eq
    return out
def mdd(e): return (e/np.maximum.accumulate(e)-1).min()
rng=np.random.default_rng(7); B=600; L=20; nb=int(np.ceil(n/L))
starts=rng.integers(0,n,size=(B,nb)); idx=((starts[:,:,None]+np.arange(L)[None,None,:]).reshape(B,nb*L)%n)[:,:n]
print("上限 60% 权益对「固定 200」的影响（两年连续，1000 起）")
print(f"{'档':<18}{'终值':>8}{'回撤':>8}{'抽样终值中位':>10}{'抽样回撤中位':>10}{'P(>30)':>8}{'最低权益中位':>9}")
for lab,k,cap in [("20% 无上限",0.20,None),("20% 上限60%",0.20,0.60),("12% 无上限",0.12,None),("12% 上限60%",0.12,0.60)]:
    e=run(np.arange(n),k,cap)
    fins=[];dds=[];mins=[]
    for b in range(B):
        x=run(idx[b],k,cap); fins.append(x[-1]); dds.append(mdd(x)); mins.append(x.min())
    dds=np.array(dds)
    print(f"{lab:<18}{e[-1]:8.0f}{mdd(e):8.1%}{np.median(fins):10.0f}{np.median(dds):10.1%}{(dds<=-0.30).mean():8.1%}{np.median(mins):9.0f}")
