import pandas as pd,glob,os,json
import numpy as np
B="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive/futures"
files=glob.glob(B+"/*-5m-futures.feather")
print("files",len(files))
vol={}
for f in files:
    c=os.path.basename(f).replace("-5m-futures.feather","").replace("_USDT_USDT","")
    df=pd.read_feather(f,columns=["date","volume","close"])
    d=pd.to_datetime(df.date); q=(df.volume*df.close)
    m=pd.Series(q.values,index=d.dt.to_period("M")).groupby(level=0).sum()
    vol[c]=m
V=pd.DataFrame(vol).T.sort_index(axis=1)
print("months",list(V.columns)[:3],"...",len(V.columns))
sets=[]
for m in V.columns:
    s=V[m].dropna().sort_values(ascending=False)
    sets.append(set(s.index[:200]))
print("各月入选数",[len(x) for x in sets])
u=set().union(*sets); i=set.intersection(*sets)
print("并集",len(u),"交集",len(i))
static=json.load(open("/mnt/d/crypto-data/pools4.json"))["2025_nolook"]
print("静态池",len(static),"与每月集合平均重叠",np.mean([len(set(static)&s) for s in sets]))
