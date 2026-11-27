import pandas as pd, glob, os, json
OUT="/mnt/d/crypto-data/v3m25"
ARCH="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive/futures"
months=[f"2025-{m:02d}" for m in range(1,13)]
files=glob.glob(ARCH+"/*-5m-futures.feather")
pools={}
for f in files:
    b=os.path.basename(f).replace("-5m-futures.feather","").replace("_USDT_USDT","")
    df=pd.read_feather(f)
    df["date"]=pd.to_datetime(df.date,utc=True).dt.tz_localize(None)
    for i,mth in enumerate(months):
        st=pd.Timestamp(mth+"-01")-pd.Timedelta(days=3)
        en=pd.Timestamp(mth+"-01")+pd.offsets.MonthBegin(1)
        sub=df[(df.date>=st)&(df.date<en)]
        if len(sub)<500: continue
        d=os.path.join(OUT,f"M{i+1:02d}","futures"); os.makedirs(d,exist_ok=True)
        sub.reset_index(drop=True).to_feather(os.path.join(d,b+"-5m-futures.feather"))
        pools.setdefault(f"M{i+1:02d}",set()).add(b)
print({k:len(v) for k,v in sorted(pools.items())})
json.dump({k:sorted(v) for k,v in pools.items()},open("/mnt/d/crypto-data/mpool25.json","w"))
print("done")