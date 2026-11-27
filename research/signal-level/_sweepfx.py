import pandas as pd, numpy as np
def sim(t,f,cap=0.99):
    eq=1000.0; curve=[]
    pr=t.profit_ratio.values; mu=t.mult.values; ts=t.close_timestamp.values
    for i in range(len(t)):
        frac=min(f*mu[i],cap)
        eq*= (1+frac*pr[i])
        curve.append((ts[i],eq))
    return pd.DataFrame(curve,columns=["ts","eq"])
def stats(t,f):
    c=sim(t,f)
    e=c.eq.values; peak=np.maximum.accumulate(e); dd=e/peak-1
    mdd=dd.min()
    c["dt"]=pd.to_datetime(c.ts,unit="ms")
    mo=c.set_index("dt").eq.resample("ME").last()
    mret=mo.pct_change().dropna()
    # underwater days
    uw=(e<peak).sum()
    return dict(final=e[-1],mdd=mdd,worst=mret.min() if len(mret) else 0,
                neg=int((mret<0).sum()),months=len(mret),uw=uw/np.maximum((e>0).sum(),1))
rows=[]
for y in ["2025","2026"]:
    t=pd.read_pickle(f"/tmp/pp_{y}.pkl")
    for f in [0.05,0.08,0.10,0.12,0.15,0.18,0.20,0.25,0.30,0.35,0.40]:
        s=stats(t,f); s["year"]=y; s["f"]=f; rows.append(s)
d=pd.DataFrame(rows)
for y in ["2025","2026"]:
    print(f"== {y}")
    print(f"{'f':>5} {'终值':>8} {'收益':>8} {'最大回撤':>8} {'最差月':>8} {'负月':>4} {'水下':>6}")
    for _,r in d[d.year==y].iterrows():
        print(f"{r.f*100:5.0f} {r.final:8.0f} {r.final/1000-1:8.1%} {r.mdd:8.1%} {r.worst:8.1%} {r.neg:4d}/{r.months:<2d} {r.uw:6.0%}")
