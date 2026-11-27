import pandas as pd, numpy as np
def sim(t,f,cap=0.99):
    eq=1000.0; curve=[]
    pr=t.profit_ratio.values; mu=t.mult.values; ts=t.close_timestamp.values
    for i in range(len(t)):
        frac=min(f*mu[i],cap)
        eq*=(1+frac*pr[i])
        curve.append((ts[i],eq))
    return pd.DataFrame(curve,columns=["ts","eqv"])
def stats(t,f):
    c=sim(t,f)
    e=c.eqv.values; peak=np.maximum.accumulate(e); dd=e/peak-1
    c["dt"]=pd.to_datetime(c.ts,unit="ms")
    mo=c.set_index("dt").eqv.resample("ME").last()
    mret=mo.pct_change().dropna()
    return dict(final=e[-1],mdd=float(dd.min()),worst=float(mret.min()) if len(mret) else 0.0,
                neg=int((mret<0).sum()),months=len(mret),uw=float((e<peak).mean()))
rows=[]
for y in ["2025","2026"]:
    t=pd.read_pickle(f"/tmp/pp_{y}.pkl")
    for f in [0.05,0.08,0.10,0.12,0.15,0.18,0.20,0.25,0.30,0.35,0.40]:
        s=stats(t,f); s["year"]=y; s["f"]=f; rows.append(s)
d=pd.DataFrame(rows)
d.to_csv("/tmp/sweepfx.csv",index=False)
for y in ["2025","2026"]:
    print(f"== {y}")
    print(f"{'f':>5} {'end':>8} {'ret':>8} {'maxDD':>8} {'worstM':>8} {'negM':>7} {'UW':>6}")
    for _,r in d[d.year==y].iterrows():
        print(f"{r.f*100:5.0f} {r.final:8.0f} {r.final/1000-1:8.1%} {r.mdd:8.1%} {r.worst:8.1%} {int(r.neg):3d}/{int(r.months):<3d} {r.uw:6.0%}")
