import pandas as pd,os,json
src="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_union/futures"
coins=json.load(open("/mnt/d/crypto-data/u2026.json"))
slices={"H1":("2025-12-20","2026-06-30 23:59"),"H2":("2026-06-25","2026-11-28 23:59")}
for tag,(a,b) in slices.items():
    dst=f"/mnt/d/crypto-data/v3h/{tag}/futures"; os.makedirs(dst,exist_ok=True)
    n=0
    for c in coins:
        f=f"{src}/{c}_USDT_USDT-5m-futures.feather"
        if not os.path.exists(f): continue
        df=pd.read_feather(f)
        dcol="date" if "date" in df.columns else df.columns[0]
        df[dcol]=pd.to_datetime(df[dcol])
        m=(df[dcol]>=a)&(df[dcol]<=b)
        if m.sum()<500: continue
        df[m].reset_index(drop=True).to_feather(f"{dst}/{c}_USDT_USDT-5m-futures.feather"); n+=1
    print(tag,"coins",n)
