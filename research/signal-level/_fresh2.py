import json, zipfile, pandas as pd, numpy as np
FILES=["/mnt/d/crypto-data/bt_fin_2025-2026-11-19_04-24-59.zip","/mnt/d/crypto-data/bt_fin_2026/backtest-result-2026-11-19_03-23-56.zip"]
rows=[]
for p in FILES:
    z=zipfile.ZipFile(p); n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x][0]
    d=json.loads(z.read(n))["strategy"]; d=d[list(d.keys())[0]]
    dp=pd.DataFrame(d["daily_profit"],columns=["date","p"]); dp["date"]=pd.to_datetime(dp.date); dp=dp.sort_values("date").reset_index(drop=True)
    eq=(d["starting_balance"]+dp.p.cumsum()).to_numpy()
    for t in range(len(eq)-11):
        r11=eq[t+11]/eq[t]-1
        rows.append({"date":dp.date[t],"r11":r11,"maxfwd":(eq[t+1:t+12]/eq[t]-1).max()})
R=pd.DataFrame(rows)
print("11 天收益分布 (n=%d): 中位 %+.1f%%, p25 %+.1f%%, p10 %+.1f%%, p5 %+.1f%%, p1 %+.1f%%, 最差 %+.1f%%" % (
    len(R), R.r11.median()*100, R.r11.quantile(.25)*100, R.r11.quantile(.10)*100, R.r11.quantile(.05)*100, R.r11.quantile(.01)*100, R.r11.min()*100))
print("  11 天 <= 0 的比例: %.0f%%" % (100*(R.r11<=0).mean()))
print("  11 天 <= -10%%: %.1f%%   <= -15%%: %.1f%%   <= -20%%: %.2f%% (共 %d 次)" % (
    100*(R.r11<=-.10).mean(), 100*(R.r11<=-.15).mean(), 100*(R.r11<=-.20).mean(), (R.r11<=-.20).sum()))
print("  11 天里一次都没超过起点: %.0f%%" % (100*(R.maxfwd<=0).mean()))
print()
print("最差的 10 个 11 天窗口:")
for _,r in R.nsmallest(10,"r11").iterrows():
    print("   %s  %.1f%%" % (r.date.date(), r.r11*100))
