import glob, json, os, zipfile, pandas as pd, numpy as np
P="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
binp=json.load(open("/mnt/d/crypto-data/bin_pools_2025.json"))["pools"]
rank={}
for m in range(1,13):
    for i,c in enumerate(binp[f"2025{m:02d}"],1): rank[(c,m)]=i
okxrank={}
for m in range(1,13):
    wl=[p.split("/")[0] for p in json.load(open(f"{P}/cfg_20025_M{m:02d}.json"))["exchange"]["pair_whitelist"]]
    for i,c in enumerate(wl,1): okxrank[(c,m)]=i
def load(base, ys):
    rows=[]
    for seg in sorted(os.listdir(base)):
        zs=sorted(glob.glob(os.path.join(base,seg,"*.zip")))
        if not zs: continue
        with zipfile.ZipFile(zs[-1]) as f:
            d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
        df=pd.DataFrame(list(d["strategy"].values())[0]["trades"]); rows.append(df)
    t=pd.concat(rows,ignore_index=True)
    t["open_date"]=pd.to_datetime(t["open_date"],utc=True); t["pnl"]=t.stake_amount*t.profit_ratio
    t["coin"]=t.pair.str.replace("/USDT:USDT","",regex=False); t["m"]=t.open_date.dt.month
    return t
b=load("/mnt/d/crypto-data/bt_b200",None)
b["rank"]=[rank.get((c,m),999) for c,m in zip(b.coin,b.m)]
bins=[0,50,100,150,200,999]
lab=["1-50","51-100","101-150","151-200","不在池中"]
b["bucket"]=pd.cut(b["rank"],bins=bins,labels=lab)
g=b.groupby("bucket",observed=True).agg(n=("pnl","size"),mean_pr=("profit_ratio","mean"),total=("pnl","sum"),win=("profit_ratio",lambda s:(s>0).mean()))
g["mean_pr"]*=100; g["win"]*=100
print("== 币安交易：按该币当月成交额排名（币安池）分组 ==")
print(g.round(2).to_string())
o=load("/mnt/d/crypto-data/bt_fx200",None)
o=o[o.open_date.dt.year==2025]
o["rank"]=[okxrank.get((c,m),999) for c,m in zip(o.coin,o.m)]
o["bucket"]=pd.cut(o["rank"],bins=bins,labels=lab)
h=o.groupby("bucket",observed=True).agg(n=("pnl","size"),mean_pr=("profit_ratio","mean"),total=("pnl","sum"))
h["mean_pr"]*=100
print("\n== OKX 交易：按该币当月排名（OKX 池）分组 ==")
print(h.round(2).to_string())
print("\nOKX monthly pnl:", " ".join(f"{k:%m}:{v:+.0f}" for k,v in o.set_index("close_date").pnl.resample("ME").sum().items()))
