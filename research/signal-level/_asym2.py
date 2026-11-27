import pandas as pd, numpy as np
t=pd.concat([pd.read_pickle("/tmp/pp_2025.pkl"),pd.read_pickle("/tmp/pp_2026.pkl")],ignore_index=True)
pr=t.profit_ratio.values.astype(float); mu=t.mult.values.astype(float)
def f_of(dd, mode):
    base={"step12":0.12,"step15":0.15,"step18":0.18,"flat12":0.12,"flat15":0.15,"flat18":0.18}[mode]
    if mode.startswith("flat"): return base
    if dd>-0.10: return base
    if dd>-0.20: return base*0.72
    if dd>-0.30: return base*0.45
    return base*0.28
def run(seq, mode):
    eq=1.0; peak=1.0; e=np.empty(len(seq)); rec=[]; hit=False
    for i,j in enumerate(seq):
        dd=eq/peak-1
        eq*= 1.0 + min(f_of(dd,mode)*mu[j],0.99)*pr[j]
        if eq>peak:
            peak=eq
            if hit: rec.append(i); hit=False
        else:
            if dd<=-0.20: hit=True
        e[i]=eq
    return e,rec
rng=np.random.default_rng(3); B=800; n=len(t); L=20; nb=int(np.ceil(n/L))
starts=rng.integers(0,n,size=(B,nb))
idx=((starts[:,:,None]+np.arange(L)[None,None,:]).reshape(B,nb*L)%n)[:,:n]
print(f"{'规则':<8}{'终值中位':>9}{'p10':>7}{'回撤中位':>9}{'P(>30)':>8}{'P(>50)':>8}")
for mode in ["flat12","step12","flat15","step15","flat18","step18"]:
    fins=[];dds=[]
    for b in range(B):
        e,_=run(idx[b],mode); peak=np.maximum.accumulate(e); dds.append((e/peak-1).min()); fins.append(e[-1])
    dds=np.array(dds)
    print(f"{mode:<8}{np.median(fins):9.2f}{np.percentile(fins,10):7.2f}{np.median(dds):9.1%}{(dds<=-0.30).mean():8.1%}{(dds<=-0.50).mean():8.1%}")
# 实际顺序（2025→2026 连续）上的四条曲线
seq=np.arange(n)
for mode in ["flat12","step12","step15","step18"]:
    e,_=run(seq,mode); peak=np.maximum.accumulate(e)
    print(mode,"实际序列 终值 %.2f 最大回撤 %.1f%%"%(e[-1],(e/peak-1).min()*100))
