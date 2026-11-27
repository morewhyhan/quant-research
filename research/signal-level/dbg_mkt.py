import pandas as pd, numpy as np
S="/mnt/d/crypto-data/sigval"
D="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive/futures"
b=pd.read_feather(f"{D}/BTC_USDT_USDT-5m-futures.feather", columns=["date","close"])
b["date"]=pd.to_datetime(b["date"],utc=True)
s=pd.Series(b["close"].to_numpy(), index=b["date"]).sort_index()
r=s.pct_change(12)
print("btc 1h ret pct describe:")
print((r*100).describe().round(3).to_string())
print("n rows", len(s), "span", s.index[0], s.index[-1])
print(s.index.to_series().diff().value_counts().head(3).to_string())
m=pd.read_feather(f"{S}/mkt_okx_2025.ft")
print(m[["br1","mkt1","btc_ret1h"]].describe().round(4).to_string())
