import json,glob,os,zipfile
import pandas as pd, numpy as np
O="/mnt/d/crypto-data/bt_pp"
def load(tag):
    fs=sorted(glob.glob(f"{O}/{tag}/*.zip"),key=os.path.getmtime)
    if not fs: return None
    z=zipfile.ZipFile(fs[-1]); nm=[n for n in z.namelist() if n.endswith(".json") and "backtest-result" in n][0]
    d=json.loads(z.read(nm)); s=list(d["strategy"].values())[0]
    t=pd.DataFrame(s["trades"]) if s.get("trades") else pd.DataFrame()
    if not len(t): return t
    t=t.sort_values("close_timestamp").reset_index(drop=True)
    eq=1000.0+np.concatenate([[0],np.cumsum(t.profit_abs.values)[:-1]])
    t["equity"]=eq
    t["mult"]=(t.stake_amount/eq)/0.20
    return t
def series(tags):
    out=[]
    for tg in tags:
        t=load(tg)
        if t is None or not len(t): continue
        out.append(t)
    return pd.concat(out,ignore_index=True) if out else pd.DataFrame()
for y,tags in [("2025",[f"y25M{i:02d}" for i in range(1,13)]),("2026",[f"y26M{i:02d}" for i in range(1,12)])]:
    t=series(tags)
    t.to_pickle(f"/tmp/pp_{y}.pkl")
    print(y,"trades",len(t),"mult mean %.2f max %.2f"%(t.mult.mean(),t.mult.max()),
          "profit_ratio mean %.3f%% sd %.2f%%"%(t.profit_ratio.mean()*100,t.profit_ratio.std()*100))
