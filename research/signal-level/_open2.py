import json, zipfile, pandas as pd, numpy as np
FILES=["/mnt/d/crypto-data/bt_fin_2025-2026-11-19_04-24-59.zip","/mnt/d/crypto-data/bt_fin_2026/backtest-result-2026-11-19_03-23-56.zip"]
def maxdd(eq):
    p=np.maximum.accumulate(eq); return float((1-eq/p).max())
out=[]
for p in FILES:
    z=zipfile.ZipFile(p); n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x][0]
    d=json.loads(z.read(n))["strategy"]; d=d[list(d.keys())[0]]
    T=pd.DataFrame(d["trades"]); T["ts"]=pd.to_datetime(T.close_timestamp,unit="ms",utc=True); T=T.sort_values("ts").reset_index(drop=True)
    T["day"]=T.ts.dt.normalize(); days=T.day.drop_duplicates().sort_values().reset_index(drop=True)
    for t in days[::2]:
        sub=T[T.day>=t].reset_index(drop=True)
        if len(sub)<10: continue
        e=1000.0; eqs=[e]; hit=None; rec=None
        for i,r in sub.iterrows():
            stake=min(r.stake_amount/1000.0*1000, e*0.993); e+=r.profit_ratio*stake; eqs.append(e)
            if rec is None and e>=1000.0 and i>0: rec=sub.ts[i]
            if e>=2500: hit=i; break
        eqs=np.array(eqs); dd=maxdd(eqs)
        out.append({"dd":dd,"d25":(sub.ts[hit]-sub.ts[0]).days if hit is not None else np.nan,
                    "drec":(rec-sub.ts[0]).days if rec is not None else np.nan})
O=pd.DataFrame(out)
for lo,hi in [(0,.2),(.2,.3),(.3,.4),(.4,9)]:
    s=O[(O.dd>=lo)&(O.dd<hi)]
    if len(s)<3: continue
    print("回撤 %2.0f-%2.0f%% 的开局: n=%3d  回到起点 中位 %.0f 天  到 2.5 倍 中位 %s 天  60 天内到 2.5 倍 %.0f%%" % (
        lo*100,hi*100,len(s), s.drec.median(), ("%.0f"%s.d25.median()) if s.d25.notna().any() else "-", 100*s.d25.notna().mean()))
print()
print("全部开局: 回到起点(哪怕只回一次) 中位 %.0f 天, p75 %.0f, p90 %.0f" % (O.drec.median(), O.drec.quantile(.75), O.drec.quantile(.9)))
print("  回撤>=20%% 的开局: 中位 %.0f 天, p75 %.0f, p90 %.0f" % (
    O[O.dd>=.2].drec.median(), O[O.dd>=.2].drec.quantile(.75), O[O.dd>=.2].drec.quantile(.9)))
