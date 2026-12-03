import glob, json, os, zipfile, pandas as pd, numpy as np
base="/mnt/d/crypto-data/bt_b200"
rows=[]
for seg in sorted(os.listdir(base)):
    zs=sorted(glob.glob(os.path.join(base,seg,"*.zip")))
    if not zs: continue
    with zipfile.ZipFile(zs[-1]) as f:
        d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    st=list(d["strategy"].values())[0]
    df=pd.DataFrame(st["trades"]); df["seg"]=seg; rows.append(df)
t=pd.concat(rows,ignore_index=True)
t["close_date"]=pd.to_datetime(t["close_date"],utc=True)
t=t.sort_values("close_date").reset_index(drop=True)
t["mult"]=t.stake_amount/200.0
def sim(F):
    eq=1000.0; path=[eq]; peaks=[eq]; mdd=0
    for _,r in t.iterrows():
        stake=min(F*r["mult"], 0.6*eq)
        eq+= stake*r["profit_ratio"]
        path.append(eq); mdd=min(mdd, eq/max(path)-1)
    return eq, mdd*100
print("F  final  ret%  maxDD%")
for F in [100,120,150,200,300,400]:
    e,m=sim(F); print("%4d %8.1f %7.1f%% %6.1f%%"%(F,e,(e/1000-1)*100,m))
# per-coin contribution at F=200
t["pnl200"]=(t.stake_amount*t.profit_ratio)
g=t.groupby("base_currency" if "base_currency" in t.columns else "pair").pnl200.sum().sort_values()
print("\nTOP WIN"); print(g.tail(8).round(1).to_string())
print("\nTOP LOSS"); print(g.head(8).round(1).to_string())
print("\nSIDE"); print(t.groupby(t.is_short.astype(bool)).agg(n=("profit_ratio","size"),pnl=("pnl200","sum"),avg=("profit_ratio","mean")).round(3).to_string())
print("\nsum top5 win %.1f  sum all %.1f"%(g.tail(5).sum(), g.sum()))
print("count coins %d, %% positive %.1f%%"%(len(g),(g>0).mean()*100))
print("\nsegment boundary closes:", int(t.groupby("seg").tail(1).shape[0]))
print(t.groupby("seg").tail(1)[["pair","close_date","profit_ratio"]].round(3).to_string())
