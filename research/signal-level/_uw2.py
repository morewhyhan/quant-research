import json, zipfile, pandas as pd, numpy as np
FILES=["/mnt/d/crypto-data/bt_fin_2025-2026-11-19_04-24-59.zip","/mnt/d/crypto-data/bt_fin_2026/backtest-result-2026-11-19_03-23-56.zip"]
eps=[]; rows=[]
for p in FILES:
    z=zipfile.ZipFile(p); n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x][0]
    d=json.loads(z.read(n))["strategy"]; d=d[list(d.keys())[0]]
    dp=pd.DataFrame(d["daily_profit"],columns=["date","p"]); dp["date"]=pd.to_datetime(dp.date); dp=dp.sort_values("date").reset_index(drop=True)
    dp["bal"]=d["starting_balance"]+dp.p.cumsum(); dp["pk"]=dp["bal"].cummax(); dp["dd"]=1-dp["bal"]/dp["pk"]
    rows.append(dp.assign(year=dp.date.dt.year))
    cur=None
    for i,r in dp.iterrows():
        if r.dd>0.0005:
            if cur is None: cur={"s":r.date,"mx":r.dd}
            cur["mx"]=max(cur["mx"],r.dd); cur["e"]=r.date
        else:
            if cur: cur["dur"]=(cur["e"]-cur["s"]).days+1; eps.append(cur); cur=None
    if cur: cur["dur"]=(cur["e"]-cur["s"]).days+1; cur["open"]=True; eps.append(cur)
A=pd.DataFrame(eps)
sh=A[A.mx<=0.20]
print("浅水段(<=20%%) %d 个: 中位 %d 天, p75 %d, p90 %d, 最长 %d" % (len(sh), sh.dur.median(), sh.dur.quantile(.75), sh.dur.quantile(.9), sh.dur.max()))
print("  其中 >=15 天的有 %d 个:" % (sh.dur>=15).sum())
for _,r in sh[sh.dur>=15].sort_values("dur",ascending=False).iterrows():
    print("    %s→%s  %d天  最深 %.1f%%" % (r.s.date(), r.e.date(), r.dur, r.mx*100))
print("深水段(>20%%) %d 个: 持续 %s 天, 最深 %s" % (len(A[A.mx>0.2]), list(A[A.mx>0.2].dur), list((A[A.mx>0.2].mx*100).round(1))))
# P(go deeper than 20% | currently 10-20%)
dp=pd.concat(rows).reset_index(drop=True)
hits=0; tot=0
for i in range(len(dp)):
    if 0.10<=dp.dd[i]<=0.20:
        j=i
        while j+1<len(dp) and dp.dd[j]>0.0005: j+=1
        seg=dp.dd[i:j+1]
        tot+=1
        if seg.max()>0.20: hits+=1
print("从 10-20%% 的某一天出发, 最终跌破 20%% 的概率: %.0f%% (n=%d)" % (100*hits/tot, tot))
# days to recover measured for the ongoing live-like case: dd 18%
