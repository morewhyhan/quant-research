import json, zipfile, glob, os, sys
import pandas as pd, numpy as np

FILES = ["/mnt/d/crypto-data/bt_fin_2025-2026-11-19_04-24-59.zip",
         "/mnt/d/crypto-data/bt_fin_2026/backtest-result-2026-11-19_03-23-56.zip"]

def load(p):
    z=zipfile.ZipFile(p); n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x][0]
    S=json.loads(z.read(n))["strategy"]; d=S[list(S.keys())[0]]
    dp=pd.DataFrame(d["daily_profit"], columns=["date","profit_abs"])
    dp["date"]=pd.to_datetime(dp.date); dp=dp.sort_values("date")
    dp["bal"]=d["starting_balance"]+dp.profit_abs.cumsum()
    dp["peak"]=dp["bal"].cummax(); dp["dd"]=1-dp["bal"]/dp["peak"]
    return dp, d

allrows=[]
for p in FILES:
    dp,d = load(p)
    yr = str(dp.date.iloc[0].year)
    print("=== %s   final %.0f  (%+.1f%%)  freqtrade maxDD %.2f%%  days %d" % (
        yr, d["final_balance"], d["profit_total"]*100, d["max_drawdown_account"]*100, len(dp)))
    b = pd.cut(dp.dd*100, [-.01,0.001,10,20,30,100], labels=["0","0-10","10-20","20-30",">30"])
    print("  时间占比:", (b.value_counts(normalize=True).sort_index()*100).round(1).to_dict())
    # episodes
    inuw = dp.dd>0.0005
    eps=[]; cur=None
    for i,r in dp.iterrows():
        if r.dd>0.0005:
            if cur is None: cur={"start":r.date,"peak":r.peak,"max":r.dd,"i0":i}
            cur["max"]=max(cur["max"],r.dd); cur["end"]=r.date
        else:
            if cur is not None: cur["dur"]=(cur["end"]-cur["start"]).days+1; cur["recovered"]=True; eps.append(cur); cur=None
    if cur is not None:
        cur["dur"]=(cur["end"]-cur["start"]).days+1; cur["recovered"]=False; eps.append(cur)
    print("   水下段 %d 个:" % len(eps))
    for e in eps:
        print("      %s→%s  %3d天  最深 %.1f%%  %s" % (e["start"].date(), e["end"].date(), e["dur"], e["max"]*100, "已修复" if e["recovered"] else "未修复"))
    for e in eps: allrows.append({"year":yr,"dur":e["dur"],"max":e["max"]*100,"rec":e["recovered"]})
    # conditional: from a day with dd in 10-20, days until new high
    idx=list(dp.index); fwd=[]
    for i in idx:
        if 0.10 <= dp.dd[i] <= 0.20:
            j=i; n=0
            while j+1 < len(dp) and n<400:
                j+=1; n+=1
                if dp.dd[j] <= 0.0005: break
            rec = dp.dd[j] <= 0.0005
            fwd.append({"days":n,"rec":rec,"deeper":dp.dd[i+1:j+1].max() if j>i else dp.dd[i]})
    if fwd:
        f=pd.DataFrame(fwd)
        f=f[f.rec]
        if len(f): print("   从 DD 10-20%% 出发恢复新高: 中位 %.0f 天, p75 %.0f, p90 %.0f (样本 %d)" % (
            f.days.median(), f.days.quantile(.75), f.days.quantile(.9), len(f)))
    print()

A=pd.DataFrame(allrows)
print("合并 %d 段水下:" % len(A))
print(" 深度<=20%% 的段 %d 个 (占 %.0f%%), 其持续天数: 中位 %.0f, p75 %.0f, p90 %.0f, 最长 %d" % (
    (A["max"]<=20).sum(), 100*(A["max"]<=20).mean(), A[A["max"]<=20].dur.median(),
    A[A["max"]<=20].dur.quantile(.75), A[A["max"]<=20].dur.quantile(.9), A[A["max"]<=20].dur.max()))
print(" 所有段持续天数: 中位 %.0f, p75 %.0f, p90 %.0f, 最长 %d" % (
    A.dur.median(), A.dur.quantile(.75), A.dur.quantile(.9), A.dur.max()))
