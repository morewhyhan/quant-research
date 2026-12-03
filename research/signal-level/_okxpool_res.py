import glob, json, os, zipfile, pandas as pd, numpy as np
def load(base):
    rows=[]
    for seg in sorted(os.listdir(base)):
        zs=sorted(glob.glob(os.path.join(base,seg,"*.zip")))
        if not zs: continue
        with zipfile.ZipFile(zs[-1]) as f:
            d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
        df=pd.DataFrame(list(d["strategy"].values())[0]["trades"]); df["seg"]=seg; rows.append(df)
    t=pd.concat(rows,ignore_index=True)
    t["open_date"]=pd.to_datetime(t["open_date"],utc=True)
    t["close_date"]=pd.to_datetime(t["close_date"],utc=True)
    t["pnl"]=t.stake_amount*t.profit_ratio
    return t.sort_values(["close_date","open_date"])
def report(name,t,start=1000.0):
    eq=start+t.pnl.cumsum().values
    peak=np.maximum.accumulate(np.r_[start,eq])[1:]
    dd=(eq-peak)/peak
    print("%-12s n=%4d  final=%7.1f (%+6.1f%%)  maxDD=%6.1f%%  win=%4.1f%%  mean=%+.3f%%  sd=%.2f%%"%(
      name,len(t),eq[-1],(eq[-1]/start-1)*100,dd.min()*100,(t.profit_ratio>0).mean()*100,
      t.profit_ratio.mean()*100,t.profit_ratio.std()*100))
    m=t.set_index("close_date").pnl.resample("ME").sum()
    print("              monthly:", " ".join(f"{k:%m}:{v:+.0f}" for k,v in m.items()))
    return eq
outs={}
for nm,base in [("BN(BN池)","/mnt/d/crypto-data/bt_b200"),("BN(OKX池)","/mnt/d/crypto-data/bt_okxpool_bin"),("OKX(OKX池)","/mnt/d/crypto-data/bt_fx200")]:
    if nm.endswith("OKX池)") and "bt_fx200" in base:
        rows=[]
        for seg in ["y25"]:
            zs=sorted(glob.glob(f"{base}/{seg}/*.zip"))
            with zipfile.ZipFile(zs[-1]) as f:
                d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
            df=pd.DataFrame(list(d["strategy"].values())[0]["trades"]); rows.append(df)
        t=pd.concat(rows,ignore_index=True)
        t["close_date"]=pd.to_datetime(t["close_date"],utc=True); t["open_date"]=pd.to_datetime(t["open_date"],utc=True)
        t["pnl"]=t.stake_amount*t.profit_ratio
        outs[nm]=report(nm,t.sort_values("close_date"))
    else:
        outs[nm]=report(nm,load(base))
print("\nOKX pool on BN data finished.")
