import pandas as pd, glob, os
for d in ["okx_2026_full","okx_2026_pool_live","okx_2026_pool"]:
    fs=glob.glob(f"/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/{d}/futures/BTC_USDT_USDT-5m-futures.feather")
    for f in fs:
        x=pd.read_feather(f,columns=["date"]); print(d,x.date.min(),x.date.max(),len(x))
