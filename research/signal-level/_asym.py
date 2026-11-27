import pandas as pd, numpy as np
t=pd.concat([pd.read_pickle("/tmp/pp_2025.pkl"),pd.read_pickle("/tmp/pp_2026.pkl")],ignore_index=True)
pr=t.profit_ratio.values.astype(float); mu=t.mult.values.astype(float)
def ladder(dd, mode):
    if mode=="flat12": return 0.12
    if mode=="flat15": return 0.15
    if mode=="flat08": return 0.08
    if mode=="step":   # 亏损时降档，回撤收窄再恢复
        if dd>-0.10: return 0.12
        if dd>-0.20: return 0.09
        if dd>-0.30: return 0.06
        return 0.04
    if mode=="linear":
        return 0.12*max(0.30, min(1.0, 1.0+1.5*dd))
    if mode=="mart":   # 反向：越亏下注越大（对照，证明不是这个）
        return min(0.40, 0.12*(1.0-2.0*dd))
def run(seq, mode):
    eq=1.0; peak=1.0; dds=[]; eqs=np.empty(len(seq))
    for i,j in enumerate(seq):
        dd=eq/peak-1
        f=ladder(dd,mode)
        eq*= 1.0 + min(f*mu[j],0.99)*pr[j]
        if eq>peak: peak=eq
        eqs[i]=eq
    return eqs
rng=np.random.default_rng(3); B=800; n=len(t); L=20; nb=int(np.ceil(n/L))
starts=rng.integers(0,n,size=(B,nb))
idx=((starts[:,:,None]+np.arange(L)[None,None,:]).reshape(B,nb*L)%n)[:,:n]
print(f"{'规则':<8}{'终值中位':>9}{'p10':>7}{'回撤中位':>9}{'P(DD>30)':>9}{'P(DD>50)':>9}{'最长水下笔数中位':>12}")
for mode in ["flat08","flat12","flat15","step","linear","mart"]:
    fins=[];dds=[];dur=[]
    for b in range(B):
        e=run(idx[b],mode); peak=np.maximum.accumulate(e); dd=e/peak-1
        fins.append(e[-1]); dds.append(dd.min())
    print(f"{mode:<8}{np.median(fins):9.2f}{np.percentile(fins,10):7.2f}{np.median(dds):9.1%}{(np.array(dds)<=-0.30).mean():9.1%}{(np.array(dds)<=-0.50).mean():9.1%}", end="")
    # 最长水下
    for b in range(min(B,200)):
        e=run(idx[b],mode); peak=np.maximum.accumulate(e); uw=e<peak-1e-12
        c=0;m=0
        for v in uw:
            c=c+1 if v else 0; m=max(m,c)
        dur.append(m)
    print(f"{np.median(dur):12.0f}")
