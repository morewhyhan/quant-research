import numpy as np, pandas as pd
t=pd.read_csv("/mnt/d/crypto-data/bt_bhist/trades.csv.gz",parse_dates=["open_date","close_date"],dtype={"month":str})
t["year"]=t.close_date.dt.year
t["hold"]=(t.close_date-t.open_date).dt.total_seconds()/3600
g=t.groupby("year").agg(n=("profit_abs","size"), sd=("profit_ratio","std"),
                        hold_med=("hold","median"), hold_mean=("hold","mean"),
                        absret=("profit_ratio", lambda s: s.abs().median()))
g["sd"]*=100; g["absret"]*=100
print(g.round(2).to_string())
# signal frequency: trades per day in month dirs
d=t.groupby(t.close_date.dt.date).size()
print("\ntrades/day overall %.2f" % d.mean())
print(t.groupby("year").apply(lambda x: len(x)/x.close_date.dt.date.nunique(), include_groups=False).round(2).to_string())
