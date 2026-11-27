import pandas as pd, glob, os, json
OUT="/mnt/d/crypto-data/v3m25"
ARCH="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive/futures"
UNION="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_union/futures"
months=[f"2025-{m:02d}" for m in range(1,13)]
pools={}
for f in glob.glob(ARCH+"/*-5m-futures.feather"):
    b=os.path.basename(f)
    base=b.replace("-5m-futures.feather","").replace("_USDT_USDT","")
    df=pd.read_feather(f)
    d=pd.to_datetime(df.date)
    for i,mth in enumerate(months):
        st=pd.Timestamp(mth+"-01",tz="UTC")-pd.Timedelta(days=3)
        en=pd.Timestamp(mth+"-01",tz="UTC")+pd.offsets.MonthBegin(1)
        sub=df[(d>=st)&(d<en)]
        if len(sub)<500: continue
        o=os.path.join(OUT,f"M{i+1:02d}","futures"); os.makedirs(o,exist_ok=True)
        sub.reset_index(drop=True).to_feather(os.path.join(o,b))
        pools.setdefault(f"M{i+1:02d}",set()).add(base)
print("2025",{k:len(v) for k,v in sorted(pools.items())})
json.dump({k:sorted(v) for k,v in pools.items()},open("/mnt/d/crypto-data/mpool25.json","w"))
# 2026 M01 rebuild keeping tz
o26="/mnt/d/crypto-data/union_m/M01/futures"
import shutil; shutil.rmtree("/mnt/d/crypto-data/union_m/M01",ignore_errors=True); os.makedirs(o26,exist_ok=True)
n=0
for f in glob.glob(UNION+"/*-5m-futures.feather"):
    b=os.path.basename(f)
    df=pd.read_feather(f); d=pd.to_datetime(df.date)
    sub=df[(d>=pd.Timestamp("2024-12-25",tz="UTC"))&(d<pd.Timestamp("2026-02-03",tz="UTC"))]
    if len(sub)<500: continue
    sub.reset_index(drop=True).to_feather(os.path.join(o26,b)); n+=1
print("M01_2026",n)