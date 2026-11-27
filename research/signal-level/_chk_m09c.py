import pandas as pd,glob
f=glob.glob("/mnt/d/crypto-data/v3m25/M09/futures/BTC_USDT_USDT-5m-futures.feather")[0]
df=pd.read_feather(f,columns=["date"])
d=pd.to_datetime(df.date)
print(len(d),"min",d.min(),"max",d.max())
print("unique days",d.dt.date.nunique())
vc=d.dt.date.value_counts().sort_index()
print(vc.head(3)); print(vc.tail(3))
print("gaps>10m:",(d.diff().dt.total_seconds()>600).sum())
