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
    for t in days:
        sub=T[(T.day>=t)&(T.day<t+pd.Timedelta(days=11))].reset_index(drop=True)
        if len(sub)<8: continue
        e=1000.0; eqs=[e]
        for _,r in sub.iterrows():
            stake=min(r.stake_amount, e*0.993); e+=r.profit_ratio*stake; eqs.append(e)
        out.append({"r11":e/1000-1,"dd11":maxdd(np.array(eqs))})
O=pd.DataFrame(out)
print("开局头 11 天 (n=%d):" % len(O))
print("  收益: 中位 %+.1f%%, p10 %+.1f%%, p5 %+.1f%%, p2 %+.1f%%, 最差 %+.1f%%" % (
    O.r11.median()*100, O.r11.quantile(.1)*100, O.r11.quantile(.05)*100, O.r11.quantile(.02)*100, O.r11.min()*100))
print("  <= -20%% 的比例: %.1f%%  (%d 次)   <= -15%%: %.1f%%" % (100*(O.r11<=-.2).mean(), (O.r11<=-.2).sum(), 100*(O.r11<=-.15).mean()))
print("  头 11 天最深回撤: 中位 %.1f%%, p75 %.1f%%, p90 %.1f%%, 最深 %.1f%%" % (
    O.dd11.median()*100, O.dd11.quantile(.75)*100, O.dd11.quantile(.9)*100, O.dd11.max()*100))
print("  头 11 天回撤 >= 20%% 的比例: %.1f%%" % (100*(O.dd11>=.2).mean()))
