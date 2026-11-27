
import glob,os,re
import pandas as pd, numpy as np
D="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data"
OUT=f"{D}/okx_2026_union/futures"
os.makedirs(OUT,exist_ok=True)
SRC=[("okx_12m_archive",1),("okx_2026_combined",2),("okx_2026_octnov",3),("okx_2026_octnov2",4),
     ("okx_2026_full",5),("okx_2026_tail",6),("okx_recent_5m",7),("okx_2026_pool_live",8),("okx_2026_pool",9)]
coins=set()
for d,_ in SRC:
    for f in glob.glob(f"{D}/{d}/futures/*5m-futures.feather"):
        coins.add(os.path.basename(f).replace("-5m-futures.feather",""))
coins=sorted(coins)
print("coins",len(coins),flush=True)
T0=pd.Timestamp("2026-01-01",tz="UTC"); T1=pd.Timestamp("2026-11-28",tz="UTC")
ok=0;bad=0;cov={}
for i,c in enumerate(coins):
    parts=[]
    for d,prio in SRC:
        f=f"{D}/{d}/futures/{c}-5m-futures.feather"
        if not os.path.exists(f): continue
        try: x=pd.read_feather(f)
        except Exception: continue
        x["date"]=pd.to_datetime(x["date"],utc=True)
        x=x[["date","open","high","low","close","volume"]].copy()
        x["prio"]=prio; parts.append(x)
    if not parts: bad+=1; continue
    a=pd.concat(parts,ignore_index=True)
    a=a[(a.date>=T0-pd.Timedelta(days=8))&(a.date<T1)]
    a=a.sort_values(["date","prio"]).drop_duplicates("date",keep="last").drop(columns="prio")
    a=a.dropna(subset=["close"]).reset_index(drop=True)
    if len(a)<1000: bad+=1; continue
    a["volume"]=a["volume"].fillna(0).astype("float32")
    a.to_feather(f"{OUT}/{c}-5m-futures.feather")
    ok+=1; cov[c]=(a.date.min(),a.date.max(),len(a))
    if (i+1)%50==0: print("...",i+1,flush=True)
print("wrote",ok,"skipped",bad)
rows=[(c,str(v[0])[:10],str(v[1])[:10],v[2]) for c,v in cov.items()]
pd.DataFrame(rows,columns=["coin","start","end","bars"]).to_csv(f"{D}/../..//quant-research/data/private/union_cov.csv",index=False)
print(pd.DataFrame(rows,columns=["coin","start","end","bars"]).end.value_counts().head(8))
