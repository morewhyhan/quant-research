import pandas as pd, glob
f=glob.glob("/mnt/d/crypto-data/binance-um-5m/futures/BTC_USDT_USDT-5m-futures.feather")
print(f)
d=pd.read_feather(f[0])
print(d.columns.tolist(), d.shape, d.dtypes.to_dict())
print(d.head(3)); print(d.tail(2))
