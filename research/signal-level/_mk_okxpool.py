import json, os, copy
import pandas as pd
P="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
BN="/mnt/d/crypto-data/binance-um-5m/futures"
DST="/mnt/d/crypto-data/bm25"
BASE=json.load(open(f"{P}/cfg_b200_25_M01.json"))
avail={f[:-len("_USDT_USDT-5m-futures.feather")] for f in os.listdir(BN) if f.endswith(".feather")}
for m in range(1,13):
    k=f"2025{m:02d}"; mm=f"{m:02d}"
    okx=[p.split("/")[0] for p in json.load(open(f"{P}/cfg_20025_M{mm}.json"))["exchange"]["pair_whitelist"]]
    syms=[c for c in okx if c in avail]
    lo=pd.Timestamp(year=2025,month=m,day=1,tz="UTC")-pd.Timedelta(days=3)
    hi=(pd.Timestamp(year=2025,month=m,day=1,tz="UTC")+pd.offsets.MonthBegin(1,normalize=True))+pd.Timedelta(days=2)
    d=os.path.join(DST,f"M{mm}","futures"); os.makedirs(d,exist_ok=True)
    added=0
    for c in syms:
        out=os.path.join(d,f"{c}_USDT_USDT-5m-futures.feather")
        if os.path.exists(out): continue
        df=pd.read_feather(os.path.join(BN,f"{c}_USDT_USDT-5m-futures.feather"))
        part=df[(df["date"]>=lo)&(df["date"]<hi)]
        if part.empty: continue
        part.reset_index(drop=True).to_feather(out); added+=1
    cfg=copy.deepcopy(BASE)
    cfg["bot_name"]="bin_okxpool_"+k
    cfg["exchange"]["pair_whitelist"]=[f"{c}/USDT:USDT" for c in syms]
    json.dump(cfg, open(f"{P}/cfg_okxpool_b200_25_M{mm}.json","w"), indent=1)
    print(k,"pairs",len(syms),"added slices",added, flush=True)
