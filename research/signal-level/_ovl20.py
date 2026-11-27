
import pandas as pd
p="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_full/futures/AKE_USDT_USDT-5m-futures.feather"
df=pd.read_feather(p); df["date"]=pd.to_datetime(df["date"],utc=True)
w=df[(df.date>="2026-11-04 13:00")&(df.date<="2026-11-04 15:10")]
print(w[["date","open","high","low","close"]].to_string())
