
import json,glob,os,pandas as pd
root="/mnt/c/Users/why/Desktop/ft_userdata/"
live=[x.split("/")[0] for x in json.load(open(root+"quant-research/data/private/live-replica/config.json"))["exchange"]["pair_whitelist"]]
srcs=["okx_2026_combined","okx_2026_full","okx_2026_tail","okx_12m_archive","okx_recent_5m"]
out=root+"user_data/data/okx_2026_pool_live/futures"; os.makedirs(out,exist_ok=True)
s=pd.Timestamp("2026-01-01",tz="UTC"); e=pd.Timestamp("2026-11-28",tz="UTC")
n=0
for sym in live:
    fr=[]
    for dd in srcs:
        for f in glob.glob(root+f"user_data/data/{dd}/futures/{sym}_USDT_USDT-5m-futures.feather"):
            try: df=pd.read_feather(f)
            except Exception: continue
            if "date" not in df.columns: continue
            df["date"]=pd.to_datetime(df["date"],utc=True); df=df[(df.date>=s)&(df.date<e)]
            if len(df): fr.append(df)
    if not fr: continue
    m=pd.concat(fr).sort_values("date").drop_duplicates("date",keep="last")
    m.to_feather(out+f"/{sym}_USDT_USDT-5m-futures.feather"); n+=1
print("merged",n,"of",len(live))
