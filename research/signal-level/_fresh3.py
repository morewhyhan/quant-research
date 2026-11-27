import json, zipfile, pandas as pd, numpy as np
FILES=["/mnt/d/crypto-data/bt_fin_2025-2026-11-19_04-24-59.zip","/mnt/d/crypto-data/bt_fin_2026/backtest-result-2026-11-19_03-23-56.zip"]
rows=[]
for p in FILES:
    z=zipfile.ZipFile(p); n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x][0]
    d=json.loads(z.read(n))["strategy"]; d=d[list(d.keys())[0]]
    dp=pd.DataFrame(d["daily_profit"],columns=["date","p"]); dp["date"]=pd.to_datetime(dp.date); dp=dp.sort_values("date").reset_index(drop=True)
    E=(d["starting_balance"]+dp.p.cumsum()).to_numpy()
    for t in range(len(E)-11):
        rows.append({"yy":p,"t":t,"date":dp.date[t],"r11":E[t+11]/E[t]-1})
R=pd.DataFrame(rows).sort_values("r11").head(12)
print("最差 12 个 11 天窗口的后续：")
for _,r in R.iterrows():
    z=zipfile.ZipFile(r.yy); n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x][0]
    d=json.loads(z.read(n))["strategy"]; d=d[list(d.keys())[0]]
    dp=pd.DataFrame(d["daily_profit"],columns=["date","p"]); dp["date"]=pd.to_datetime(dp.date); dp=dp.sort_values("date").reset_index(drop=True)
    E=(d["starting_balance"]+dp.p.cumsum()).to_numpy()
    t=int(r.t); start=E[t]; lim=len(E); j=t+1
    while j<lim and E[j]<=start: j+=1
    seg=E[t:j+1] if j<lim else E[t:]
    print("   %s  11天 %6.1f%%   回到起点: %-8s  期间最深 %.1f%%" % (
        r.date.date(), r.r11*100, ("%d 天" % (j-t)) if j<lim else "未修复", (1-seg.min()/start)*100))
