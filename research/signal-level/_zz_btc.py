import os
p="/mnt/d/crypto-data/binance-um-5m/futures/BTC_USDT_USDT-5m-futures.feather"
print(os.path.exists(p), os.path.getsize(p) if os.path.exists(p) else None)
import pandas as pd
x=pd.read_feather(p,columns=["date","close"])
print(x.shape, str(x.dtypes.to_dict()), x.date.min(), x.date.max())
