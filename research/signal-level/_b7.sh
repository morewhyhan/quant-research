#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python - <<'PY'
import pandas as pd, glob, os
p='/mnt/d/crypto-data/binance-um-5m/futures/ETH_USDT_USDT-5m-futures.feather'
df=pd.read_feather(p)
print(df.shape, list(df.columns))
print(df['date'].min(), df['date'].max())
print(df.tail(2).to_string())
fs=sorted(glob.glob('/mnt/d/crypto-data/binance-um-5m/futures/*.feather'))
print("files:", len(fs))
PY