import pandas as pd, numpy as np
rng=np.random.default_rng(7)
t=pd.concat([pd.read_pickle("/tmp/pp_2025.pkl"),pd.read_pickle("/tmp/pp_2026.pkl")],ignore_index=True)
pr=t.profit_ratio.values; mu=t.mult.values; n=len(t)
B=2000; L=20
nb=int(np.ceil(n/L))
starts=rng.integers(0,n,size=(B,nb))
idx=(starts[:,:,None]+np.arange(L)[None,None,:]).reshape(B,nb*L)%n
idx=idx[:,:n]
print("paths",B,"trades/path",n)
res=[]
for f in [0.05,0.08,0.10,0.12,0.15,0.18,0.20,0.25,0.30,0.35,0.40]:
    lr=np.log1p(np.minimum(f*mu,0.99)*pr)
    x=lr[idx]
    c=np.cumsum(x,axis=1)
    e=np.exp(c)
    peak=np.maximum.accumulate(e,axis=1)
    dd=(e/peak-1).min(axis=1)
    fin=e[:,-1]
    uw=(e<peak).mean(axis=1)
    res.append(dict(f=f,med=np.median(fin),p10=np.percentile(fin,10),p90=np.percentile(fin,90),
        loss=float((fin<1).mean()),dd20=float((dd<=-0.20).mean()),dd30=float((dd<=-0.30).mean()),
        dd50=float((dd<=-0.50).mean()),ddmed=float(np.median(dd)),uwmed=float(np.median(uw))))
d=pd.DataFrame(res); d.to_csv("/tmp/bs_fx.csv",index=False)
print(f"{'f':>4} {'med':>6} {'p10':>6} {'P(loss)':>8} {'DDmed':>7} {'P(DD>20)':>9} {'P(DD>30)':>9} {'P(DD>50)':>9} {'UW':>6}")
for _,r in d.iterrows():
    print(f"{r.f*100:4.0f} {r.med:6.2f} {r.p10:6.2f} {r.loss:8.1%} {r.ddmed:7.1%} {r.dd20:9.1%} {r.dd30:9.1%} {r.dd50:9.1%} {r.uwmed:6.0%}")
