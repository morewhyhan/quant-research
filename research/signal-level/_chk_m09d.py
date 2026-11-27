import pandas as pd,glob,os,numpy as np
tot=0;zs=0;n=0;flat=0
for f in glob.glob("/mnt/d/crypto-data/v3m25/M09/futures/*-5m-futures.feather"):
    df=pd.read_feather(f,columns=["date","close","volume"])
    n+=1; tot+=len(df); zs+=(df.volume<=0).sum()
    if df.close.nunique()<=2: flat+=1
print("coins",n,"rows",tot,"zero-vol rows",zs,"flat coins",flat)
# compare M08
tot=0;zs=0;n=0;flat=0
for f in glob.glob("/mnt/d/crypto-data/v3m25/M08/futures/*-5m-futures.feather"):
    df=pd.read_feather(f,columns=["date","close","volume"])
    n+=1; tot+=len(df); zs+=(df.volume<=0).sum()
    if df.close.nunique()<=2: flat+=1
print("M08 coins",n,"rows",tot,"zero-vol rows",zs,"flat coins",flat)
import json,zipfile
f=sorted(glob.glob("/mnt/d/crypto-data/bt_v3m/y25M09/*.zip"),key=os.path.getmtime)[-1]
z=zipfile.ZipFile(f); nm=[n for n in z.namelist() if n.endswith(".json") and "backtest-result" in n][0]
d=json.loads(z.read(nm)); s=list(d["strategy"].values())[0]
t=pd.DataFrame(s["trades"]); print(t[["pair","open_timestamp","close_timestamp","profit_ratio"]].to_string()[:1200])