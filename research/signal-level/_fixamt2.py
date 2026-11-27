import pandas as pd, numpy as np
t=pd.concat([pd.read_pickle("/tmp/pp_2025.pkl"),pd.read_pickle("/tmp/pp_2026.pkl")],ignore_index=True)
pr=t.profit_ratio.values.astype(float); mu=t.mult.values.astype(float); n=len(t)
def run(seq,k,guard=None):
    eq=1000.0; base=k*1000.0; out=np.empty(len(seq))
    for i,j in enumerate(seq):
        s=base
        if guard: s=min(s, eq*guard)
        s=min(s*mu[j], eq*0.99)
        eq+=s*pr[j]; out[i]=eq
    return out
def mdd(e): return (e/np.maximum.accumulate(e)-1).min()
rng=np.random.default_rng(5); B=800; L=20; nb=int(np.ceil(n/L))
starts=rng.integers(0,n,size=(B,nb)); idx=((starts[:,:,None]+np.arange(L)[None,None,:]).reshape(B,nb*L)%n)[:,:n]
print(f"{'规则':<28}{'终值中位':>9}{'p10':>7}{'回撤中位':>9}{'P(>30)':>8}{'P(>50)':>8}{'最低权益中位':>10}")
for lab,k,g in [("12% 固定",0.12,None),("12% 固定 + 上限40%权益",0.12,0.40),
                ("20% 固定",0.20,None),("20% 固定 + 上限40%权益",0.20,0.40),
                ("20% 固定 + 上限25%权益",0.20,0.25),
                ("40% 固定",0.40,None),("40% 固定 + 上限40%权益",0.40,0.40)]:
    fins=[];dds=[];mins=[]
    for b in range(B):
        e=run(idx[b],k,g); dds.append(mdd(e)); fins.append(e[-1]); mins.append(e.min())
    dds=np.array(dds)
    print(f"{lab:<28}{np.median(fins):9.0f}{np.percentile(fins,10):7.0f}{np.median(dds):9.1%}{(dds<=-0.30).mean():8.1%}{(dds<=-0.50).mean():8.1%}{np.median(mins):10.0f}")
