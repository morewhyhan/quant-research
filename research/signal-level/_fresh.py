import json, zipfile, pandas as pd, numpy as np
FILES=["/mnt/d/crypto-data/bt_fin_2025-2026-11-19_04-24-59.zip","/mnt/d/crypto-data/bt_fin_2026/backtest-result-2026-11-19_03-23-56.zip"]
res=[]
for p in FILES:
    z=zipfile.ZipFile(p); n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x][0]
    d=json.loads(z.read(n))["strategy"]; d=d[list(d.keys())[0]]
    dp=pd.DataFrame(d["daily_profit"],columns=["date","p"]); dp["date"]=pd.to_datetime(dp.date); dp=dp.sort_values("date").reset_index(drop=True)
    eq=(d["starting_balance"]+dp.p.cumsum()).to_numpy(); pk=np.maximum.accumulate(eq)
    near = eq/pk > 0.97   # start near high
    for t in range(len(eq)-12):
        start=eq[t]
        fwd=eq[t+1:t+13]/start-1          # 12 days forward
        # first day above start
        above=np.where(eq[t+1:]>start)[0]
        d2a=(above[0]+1) if len(above) else 10**6
        ddmin=fwd.min()
        res.append({"year":dp.date.dt.year[t],"near":bool(near[t]),"d2a":d2a,"d11":fwd[10] if len(fwd)>10 else np.nan,
                    "ddmin12":ddmin,"no_high_11": d2a>11})
R=pd.DataFrame(res)
for lab,sub in [("全部起点",R),("起点在接近高点(距峰值<3%)",R[R.near])]:
    print("== %s  n=%d" % (lab,len(sub)))
    print("   11 天内从未超过起点的比例: %.0f%%" % (100*sub.no_high_11.mean()))
    print("   第 11 天仍在起点之下的比例: %.0f%%" % (100*(sub.d11<0).mean()))
    print("   第 11 天 <= -20%% 的比例: %.1f%%" % (100*(sub.d11<=-0.20).mean()))
    print("   12 天内最深跌幅: 中位 %.1f%%, p75 %.1f%%, p90 %.1f%%, 中位绝对 %.1f%%" % (
        sub.ddmin12.median()*100, sub.ddmin12.quantile(.75)*100, sub.ddmin12.quantile(.9)*100, -sub.ddmin12.median()*100))
    a=sub[sub.d2a<10**6].d2a
    print("   回到起点之上: 中位 %.0f 天, p75 %.0f, p90 %.0f" % (a.median(), a.quantile(.75), a.quantile(.9)))
    print("   永远没回到起点之上(到数据末尾): %.0f%%" % (100*(sub.d2a>=10**6).mean()))
# conditional: starts that at day 11 are <= -15% and below start
c=R[(R.d11<=-0.15)]
print("\n== 第 11 天 <= -15%% 且低于起点: n=%d, 占 %.1f%% (全部起点), 其中 near-high %.1f%%" % (
    len(c), 100*len(c)/len(R), 100*c.near.mean()))
if len(c):
    a=c[c.d2a<10**6].d2a
    print("   之后回到起点之上: 中位 %.0f 天, p75 %.0f, p90 %.0f, 最长 %d" % (a.median(), a.quantile(.75), a.quantile(.9), a.max()))
    print("   12 天内还要再跌: 中位再跌 %.1f%%" % (-c.ddmin12.median()*100))
