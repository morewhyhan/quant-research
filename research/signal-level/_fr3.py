import glob, pandas as pd, numpy as np
fs=sorted(glob.glob("/tmp/fr/*.csv"))
df=pd.concat([pd.read_csv(f) for f in fs], ignore_index=True)
df["t"]=pd.to_datetime(df.calc_time,unit="ms",utc=True)
df=df.sort_values("t").drop_duplicates("t")
h=df.funding_interval_hours.astype(float)
per=df.last_funding_rate.astype(float)
ann=per*(24/h)*365
print("BTCUSDT 永续资金费 %s ~ %s, %d 次结算" % (df.t.min().date(), df.t.max().date(), len(df)))
print("  每次结算 均值 %+.4f%% (中位 %+.4f%%)" % (per.mean()*100, per.median()*100))
print("  年化     均值 %+.1f%%" % (ann.mean()*100))
print("  年化     中位 %+.1f%%" % (ann.median()*100))
print("  结算为负的比例 %.1f%%" % (100*(per<0).mean()))
print("  分位: p10 %+.4f%% p25 %+.4f%% p50 %+.4f%% p75 %+.4f%% p90 %+.4f%%" % tuple(np.percentile(per,[10,25,50,75,90])*100))
print("  单次极值: 最低 %+.4f%% 最高 %+.4f%%" % (per.min()*100, per.max()*100))
print("  按季度:")
df["q"]=df.t.dt.quarter
for q,g in df.groupby("q"):
    a=(g.last_funding_rate.astype(float)*(24/g.funding_interval_hours.astype(float))*365)
    print("    Q%d  年化均值 %+.1f%%  负比例 %.0f%%" % (q, a.mean()*100, 100*(g.last_funding_rate<0).mean()))
