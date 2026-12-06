
import os, glob, pandas as pd, numpy as np
for m in ("03","07","10"):
    d="/mnt/d/crypto-data/nfi25/M%s/futures"%m
    res=[]
    for f in sorted(glob.glob(os.path.join(d,"*-4h-futures.feather"))):
        try: df=pd.read_feather(f)
        except Exception: continue
        if len(df)<210: continue
        df=df.sort_values("date")
        df["sma"]=df["close"].rolling(200).mean()
        df["inup"]=df["close"]>df["sma"]
        if "date" in df.columns and df["date"].dt.tz is None: pass
        res.append(df["inup"].mean())
    if not res: print(m,"none"); continue
    res=np.array(res)
    print("M%s pairs=%d  mean=%.1f%%  median=%.1f%%  pairs with any uptrend=%d  pairs >50%% of time=%d"%(
        m,len(res),100*res.mean(),100*np.median(res),(res>0).sum(),(res>0.5).sum()))
