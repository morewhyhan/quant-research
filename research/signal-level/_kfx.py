import pandas as pd, numpy as np
t=pd.concat([pd.read_pickle("/tmp/pp_2025.pkl"),pd.read_pickle("/tmp/pp_2026.pkl")],ignore_index=True)
pr=t.profit_ratio.values; mu=t.mult.values
def g(f): return float(np.mean(np.log1p(np.minimum(f*mu,0.99)*pr)))
fs=np.arange(0.02,0.61,0.01); gs=np.array([g(f) for f in fs])
best=fs[gs.argmax()]
print("kelly f* = %.2f  g=%.4f"%(best,gs.max()))
for f in [0.10,0.12,0.15,0.20,0.25,0.30,0.40]:
    print("f=%.2f g=%.4f  (%.2f x kelly)"%(f,g(f),f/best))
# 抽样看回撤恢复
rng=np.random.default_rng(11); B=800; n=len(t); L=20; nb=int(np.ceil(n/L))
starts=rng.integers(0,n,size=(B,nb)); idx=((starts[:,:,None]+np.arange(L)[None,None,:]).reshape(B,nb*L)%n)[:,:n]
for f in [0.10,0.12,0.15,0.20]:
    lr=np.log1p(np.minimum(f*mu,0.99)*pr); e=np.exp(np.cumsum(lr[idx],axis=1))
    peak=np.maximum.accumulate(e,axis=1); dd=e/peak-1
    # length of longest underwater stretch (trades)
    uw=(e<peak-1e-12)
    dur=np.zeros(B); cur=np.zeros(B)
    for j in range(n):
        cur=np.where(uw[:,j],cur+1,0); dur=np.maximum(dur,cur)
    print("f=%.2f  DD<=-20%%的路径 %.0f%%  最长水下中位 %.0f 笔 (p90 %.0f)  末值中位 %.2f"%(
        f,(dd.min(axis=1)<=-0.20).mean()*100,np.median(dur),np.percentile(dur,90),np.median(e[:,-1])))
