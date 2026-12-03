import os, json
import numpy as np, pandas as pd
BASE="/mnt/d/crypto-data/bt_bhist"
t=pd.read_csv(os.path.join(BASE,"trades.csv.gz"),parse_dates=["close_date"],dtype={"month":str})
t["year"]=t.close_date.dt.year
t["side"]=np.where(t.is_short==1,"short","long")
gw=t.profit_abs[t.profit_abs>0].sum(); gl=-t.profit_abs[t.profit_abs<0].sum()
print("gross win %.1f  gross loss %.1f  PF %.3f  net %.1f" % (gw, gl, gw/gl, t.profit_abs.sum()))
print("\n== side x year: n / EV% ==")
p=t.pivot_table(index="year",columns="side",values="profit_ratio",aggfunc=["size","mean"])
print((p["mean"]*100).round(3).to_string()); print(p["size"].to_string())
print("\nshare short: %.1f%%" % ((t.is_short==1).mean()*100))
print("\n== hold hours by year (median) ==")
t["hold"]=(t.close_date-pd.to_datetime(t.open_date,utc=True)).dt.total_seconds()/3600
print(t.groupby("year").hold.median().round(2).to_string())
print("\n== first-year coins vs later ==")
first=t.groupby("pair").close_date.min().dt.year
t["cy"]=t.pair.map(first)
print((t.groupby("cy").profit_ratio.agg(["size","mean"]).assign(mean=lambda d:d["mean"]*100)).round(3).to_string())
print("\n== exit reasons by era ==")
t["era"]=np.where(t.year<=2021,"2020-21","2022-26")
q=t.pivot_table(index="exit_reason",columns="era",values="profit_ratio",aggfunc=["size","mean"])
print((q["mean"]*100).round(2).to_string()); print(q["size"].to_string())
