import pandas as pd, numpy as np
for f in ["/tmp/pp_2025.pkl","/tmp/pp_2026.pkl"]:
    t=pd.read_pickle(f); r=t.profit_ratio.values
    s=0;mx=0
    for x in r:
        s = s+1 if x<=0 else 0
        mx=max(mx,s)
    print(f, len(r), "max consecutive losses:", mx, " winrate %.3f"%(r>0).mean())
t=pd.concat([pd.read_pickle("/tmp/pp_2025.pkl"),pd.read_pickle("/tmp/pp_2026.pkl")],ignore_index=True)
r=t.profit_ratio.values; s=0;mx=0
for x in r:
    s=s+1 if x<=0 else 0; mx=max(mx,s)
print("combined 2305 trades, max losing streak:", mx)
nav=np.cumsum(np.where(r<0,-r,0))
# 4(1000-F)/F table
for k in [0.2,0.3,0.4,0.5,0.6,0.8,1.0]:
    F=k*1000; print("F=%4.0f  可承受连续满亏(25%%)次数 %.1f"%(F, 4*(1000-F)/F))
