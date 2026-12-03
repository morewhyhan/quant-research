import pandas as pd
t=pd.read_csv("/mnt/d/crypto-data/bt_bhist/trades.csv.gz",parse_dates=["close_date"],dtype={"month":str})
t["month"]=t.month.astype(str).str.zfill(6)
t["my"]=t.month.str[:4].astype(int); t["cy"]=t.close_date.dt.year
print("total", len(t), "dup", int(t.duplicated(["pair","open_date","close_date"]).sum()))
print(t[t.my!=t.cy].groupby(["my","cy"]).size().to_string())
