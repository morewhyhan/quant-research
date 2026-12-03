import glob, json, os, zipfile, pandas as pd, numpy as np
P="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
binp=json.load(open("/mnt/d/crypto-data/bin_pools_2025.json"))["pools"]
rank={}; okxrank={}
for m in range(1,13):
    for i,c in enumerate(binp[f"2025{m:02d}"],1): rank[(c,m)]=i
    wl=[p.split("/")[0] for p in json.load(open(f"{P}/cfg_20025_M{m:02d}.json"))["exchange"]["pair_whitelist"]]
    for i,c in enumerate(wl,1): okxrank[(c,m)]=i
def load(base):
    rows=[]
    for seg in sorted(os.listdir(base)):
        zs=sorted(glob.glob(os.path.join(base,seg,"*.zip")))
        if not zs: continue
        with zipfile.ZipFile(zs[-1]) as f:
            d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
        rows.append(pd.DataFrame(list(d["strategy"].values())[0]["trades"]))
    t=pd.concat(rows,ignore_index=True)
    for c in ("open_date","close_date"): t[c]=pd.to_datetime(t[c],utc=True)
    t["pnl"]=t.stake_amount*t.profit_ratio
    t["coin"]=t.pair.str.replace("/USDT:USDT","",regex=False); t["m"]=t.open_date.dt.month
    return t
bins=[0,50,100,150,200,999]; lab=["1-50","51-100","101-150","151-200","不在池中"]
for nm,base,rk in [("币安(币安池)","/mnt/d/crypto-data/bt_b200",rank)]:
    t=load(base); t["rank"]=[rk.get((c,m),999) for c,m in zip(t.coin,t.m)]
    t["bucket"]=pd.cut(t["rank"],bins=bins,labels=lab)
    g=t.groupby("bucket",observed=True).agg(n=("pnl","size"),mean_pr=("profit_ratio","mean"),total=("pnl","sum"))
    g["mean_pr"]*=100
    print("==",nm,"=="); print(g.round(2).to_string())
o=load("/mnt/d/crypto-data/bt_fx200"); o=o[o.open_date.dt.year==2025]
o["rank"]=[okxrank.get((c,m),999) for c,m in zip(o.coin,o.m)]
o["bucket"]=pd.cut(o["rank"],bins=bins,labels=lab)
h=o.groupby("bucket",observed=True).agg(n=("pnl","size"),mean_pr=("profit_ratio","mean"),total=("pnl","sum")); h["mean_pr"]*=100
print("\n== OKX(OKX池) =="); print(h.round(2).to_string())
mm=o.set_index("close_date").pnl.resample("ME").sum()
print("\nOKX monthly:", " ".join(f"{k:%m}:{v:+.0f}" for k,v in mm.items()))
