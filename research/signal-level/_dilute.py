import glob, json, os, zipfile, pandas as pd, numpy as np
P="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
pools={}
for m in range(1,13):
    okx=[p.split("/")[0] for p in json.load(open(f"{P}/cfg_20025_M{m:02d}.json"))["exchange"]["pair_whitelist"]]
    pools[m]=set(okx)
rows=[]
for seg in sorted(os.listdir("/mnt/d/crypto-data/bt_b200")):
    zs=sorted(glob.glob(f"/mnt/d/crypto-data/bt_b200/{seg}/*.zip"))
    with zipfile.ZipFile(zs[-1]) as f:
        d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    df=pd.DataFrame(list(d["strategy"].values())[0]["trades"]); rows.append(df)
b=pd.concat(rows,ignore_index=True)
b["open_date"]=pd.to_datetime(b["open_date"],utc=True); b["pnl"]=b.stake_amount*b.profit_ratio
b["coin"]=b.pair.str.replace("/USDT:USDT","",regex=False)
b["m"]=b.open_date.dt.month
b["in_okx_pool"]=[c in pools[m] for c,m in zip(b.coin,b.m)]
g=b.groupby("in_okx_pool").agg(n=("pnl","size"), total=("pnl","sum"), mean_pr=("profit_ratio","mean"), sd=("profit_ratio","std"))
g["mean_pr"]*=100; g["sd"]*=100
print(g.round(3).to_string())
print("\nshare of BN trades in OKX pool: %.1f%%"%((b.in_okx_pool).mean()*100))
# and OKX side: how many of OKX trades' coins are in BN pool that month
