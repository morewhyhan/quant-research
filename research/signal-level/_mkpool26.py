
import json,os,glob,pandas as pd,numpy as np
root="/mnt/c/Users/why/Desktop/ft_userdata/"
p=root+"quant-research/data/private/"
w=json.load(open(p+"cfg_2026_prior.json"))["exchange"]["pair_whitelist"]
syms=[x.split("/")[0] for x in w]
srcs=["okx_2026_combined","okx_2026_full","okx_2026_tail","okx_12m_archive","okx_recent_5m"]
out=root+"user_data/data/okx_2026_pool/futures"
os.makedirs(out,exist_ok=True)
start=pd.Timestamp("2026-01-01",tz="UTC"); end=pd.Timestamp("2026-11-28",tz="UTC")
rep=[]
for s in syms:
    fr=[]
    for dd in srcs:
        for f in glob.glob(root+f"user_data/data/{dd}/futures/{s}_USDT_USDT-5m-futures.feather"):
            try: df=pd.read_feather(f)
            except Exception: continue
            if "date" not in df.columns: continue
            df["date"]=pd.to_datetime(df["date"],utc=True)
            df=df[(df.date>=start)&(df.date<end)]
            if len(df): fr.append(df)
    if not fr: rep.append((s,0,None,None,0)); continue
    m=pd.concat(fr).sort_values("date").drop_duplicates("date",keep="last")
    m.to_feather(out+f"/{s}_USDT_USDT-5m-futures.feather")
    rep.append((s,len(m),m.date.min(),m.date.max(),len(fr)))
df=pd.DataFrame(rep,columns=["sym","rows","lo","hi","nfiles"])
full=df[(df.lo<=start+pd.Timedelta(days=10))&(df.hi>=pd.Timestamp("2026-11-20",tz="UTC"))]
print("coins",len(df),"with data",(df.rows>0).sum(),"full-range",len(full))
print("rows total %.1fM"%(df.rows.sum()/1e6))
print(df[df.rows==0].sym.tolist()[:20])
print("short:",df[(df.rows>0)&~df.sym.isin(full.sym)].sym.tolist()[:15])
