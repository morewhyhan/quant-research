import pandas as pd, numpy as np
t=pd.concat([pd.read_pickle("/tmp/pp_2025.pkl"),pd.read_pickle("/tmp/pp_2026.pkl")],ignore_index=True)
pr=t.profit_ratio.values; mu=t.mult.values
rng=np.random.default_rng(11); B=1200; n=len(t); L=20; nb=int(np.ceil(n/L))
starts=rng.integers(0,n,size=(B,nb)); idx=((starts[:,:,None]+np.arange(L)[None,None,:]).reshape(B,nb*L)%n)[:,:n]
print("== 回撤门槛（原样本）")
print(f"{'f':>4} {'P(DD>20)':>9} {'P(DD>25)':>9} {'P(DD>30)':>9} {'末值中位':>9} {'p10':>6}")
for f in [0.08,0.10,0.12,0.15,0.18,0.20,0.25,0.30]:
    e=np.exp(np.cumsum(np.log1p(np.minimum(f*mu,0.99)*pr)[idx],axis=1))
    dd=(e/np.maximum.accumulate(e,axis=1)-1).min(axis=1); fin=e[:,-1]
    print(f"{f*100:4.0f} {(dd<=-0.20).mean():9.1%} {(dd<=-0.25).mean():9.1%} {(dd<=-0.30).mean():9.1%} {np.median(fin):9.2f} {np.percentile(fin,10):6.2f}")
print()
print("== 收益打折后的稳健性（每笔盈亏乘系数）= 终值中位 / P(DD>20%)")
for k in [1.0,0.6,0.4,0.2,0.0]:
    row=[]
    for f in [0.10,0.12,0.15,0.20]:
        e=np.exp(np.cumsum(np.log1p(np.minimum(f*mu,0.99)*pr*k)[idx],axis=1))
        dd=(e/np.maximum.accumulate(e,axis=1)-1).min(axis=1)
        row.append(f"f={f*100:.0f}: {np.median(e[:,-1]):.2f}x/{(dd<=-0.20).mean()*100:.0f}%")
    print(f"k={k:.1f}  "+"  ".join(row))
