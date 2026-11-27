import json, zipfile, pandas as pd, numpy as np
FILES=["/mnt/d/crypto-data/bt_fin_2025-2026-11-19_04-24-59.zip","/mnt/d/crypto-data/bt_fin_2026/backtest-result-2026-11-19_03-23-56.zip"]
def maxdd(eq):
    p=np.maximum.accumulate(eq); return float((1-eq/p).max())
out=[]
for p in FILES:
    z=zipfile.ZipFile(p); n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x][0]
    d=json.loads(z.read(n))["strategy"]; d=d[list(d.keys())[0]]
    T=pd.DataFrame(d["trades"]); T["ts"]=pd.to_datetime(T.close_timestamp,unit="ms",utc=True); T=T.sort_values("ts").reset_index(drop=True)
    # actual opening, floor=1000, stake capped by balance
    eq=1000.0; path=[]
    for _,r in T.iterrows():
        stake=min(r.stake_amount, eq*0.993); eq+=r.profit_ratio*stake; path.append(eq)
    path=np.array(path)
    i25=np.where(path>=2500)[0]
    end=i25[0] if len(i25) else len(path)-1
    print("%s 实际开局: 到 2.5 倍 %d 天; 开局段最深回撤 %.1f%%; 11 天 %+.1f%%; 30 天 %+.1f%%; 达到 2.5 倍前共 %d 笔" % (
        d["backtest_start"][:7], (T.ts[end]-T.ts[0]).days, 100*maxdd(path[:end+1]),
        100*(path[min(10,len(path)-1)]/1000-1), 100*(path[min(29,len(path)-1)]/1000-1), end+1))
    T["day"]=T.ts.dt.normalize()
    days=T.day.drop_duplicates().sort_values().reset_index(drop=True)
    for t in days[::3]:
        sub=T[T.day>=t].reset_index(drop=True)
        if len(sub)<5: continue
        floor=1000.0; e=floor; eqs=[e]; hit=None
        for i,r in sub.iterrows():
            stake=min(r.stake_amount/1000.0*floor, e*0.993)
            e+= r.profit_ratio*stake; eqs.append(e)
            if e>=2.5*floor: hit=i; break
        eqs=np.array(eqs)
        try: d25=(sub.ts[i]-sub.ts[0]).days if hit is not None else np.nan
        except Exception: d25=np.nan
        out.append({"dd":maxdd(eqs),"d25":d25,"done":hit is not None})
O=pd.DataFrame(out)
print()
print("模拟 %d 个开局（地板=起始资金，满仓开局）:" % len(O))
print("  开局段最深回撤: 中位 %.1f%%, p75 %.1f%%, p90 %.1f%%, 最深 %.1f%%" % (
    O.dd.median()*100, O.dd.quantile(.75)*100, O.dd.quantile(.9)*100, O.dd.max()*100))
print("  开局段就吃过 >=20%% 回撤的比例: %.0f%%;  >=30%%: %.0f%%;  >=40%%: %.0f%%" % (
    100*(O.dd>=.20).mean(), 100*(O.dd>=.30).mean(), 100*(O.dd>=.40).mean()))
print("  60 天内涨到 2.5 倍(开局结束)的比例: %.0f%%" % (100*O.done.mean()))
print("  到 2.5 倍用时: 中位 %.0f 天, p75 %.0f, p90 %.0f" % (
    O.d25.median(), O.d25.quantile(.75), O.d25.quantile(.9)))
