import glob, json, os, zipfile, pandas as pd, numpy as np
def load(base):
    rows=[]
    for seg in sorted(os.listdir(base)):
        zs=sorted(glob.glob(os.path.join(base,seg,"*.zip")))
        if not zs: continue
        with zipfile.ZipFile(zs[-1]) as f:
            d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
        st=list(d["strategy"].values())[0]
        df=pd.DataFrame(st["trades"]); df["seg"]=seg; rows.append(df)
    t=pd.concat(rows,ignore_index=True)
    t["pnl"]=t.stake_amount*t.profit_ratio
    return t
b=load("/mnt/d/crypto-data/bt_b200")
o=load("/mnt/d/crypto-data/bt_fx200")
ob=o[o.seg.str.startswith("y25")].copy()
bb=b.copy()
gb=bb.groupby("pair").agg(bn=("pnl","sum"),bn_n=("pnl","size")).sort_values("bn")
go=ob.groupby("pair").agg(ok=("pnl","sum"),ok_n=("pnl","size"))
m=gb.join(go,how="inner")
print("coins in both:", len(m))
print("\n== binance worst 8 =="); print(m.head(8).round(1).to_string())
print("\n== binance best 8 =="); print(m.tail(8).round(1).to_string())
print("\n== largest ok-bin gap (bin bad / ok good) ==")
m["gap"]=m.ok-m.bn
print(m.sort_values("gap").head(10).round(1).to_string())
print("\n== binance mid (rank near median) ==")
mm=m.sort_values("bn").reset_index()
k=len(mm)//2
print(mm.iloc[k-3:k+3].round(1).to_string())
m.to_csv("/mnt/d/crypto-data/coin_pnl_both.csv")
print("saved /mnt/d/crypto-data/coin_pnl_both.csv")
