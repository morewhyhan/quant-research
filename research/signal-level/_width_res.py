import glob, os, re, zipfile, json, pandas as pd, numpy as np
base="/mnt/d/crypto-data/bt_width"
def load(v):
    rows=[]
    for d in sorted(glob.glob(os.path.join(base,v+"_M*"))):
        zs=sorted(glob.glob(os.path.join(d,"backtest-result-*.zip")),key=os.path.getmtime)
        if not zs: print("missing",d); continue
        z=zipfile.ZipFile(zs[-1])
        name=[n for n in z.namelist() if n.endswith(".json") and "config" not in n][0]
        j=json.loads(z.read(name))
        st=j["strategy"][j["strategy_name"] if "strategy_name" in j else list(j["strategy"])[0]]
        rows.append(pd.DataFrame(st["trades"]))
    return pd.concat(rows,ignore_index=True) if rows else pd.DataFrame()
out={}
for v in ["w100","w150"]:
    t=load(v)
    if t.empty: print(v,"no trades"); continue
    t["close_date"]=pd.to_datetime(t.close_date,utc=True); t=t.sort_values("close_date")
    eq=1000+t.profit_abs.cumsum(); peak=eq.cummax(); dd=(eq/peak-1).min()
    out[v]=dict(n=len(t),final=float(eq.iloc[-1]),ret=float(eq.iloc[-1]/1000-1),dd=float(dd),
                ev=float(t.profit_ratio.mean()),win=float((t.profit_abs>0).mean()),coins=int(t.pair.nunique()))
    print(v,out[v])
json.dump(out,open("/mnt/d/crypto-data/bt_width/summary.json","w"),indent=1)
