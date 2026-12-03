import glob, os, zipfile, json
import pandas as pd, numpy as np

def load(d):
    frames=[]
    for dd in sorted(glob.glob(d+"/M*")):
        zs=sorted(glob.glob(dd+"/backtest-result-*.zip"), key=os.path.getmtime)
        if not zs: continue
        z=zipfile.ZipFile(zs[-1]); n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x and "meta" not in x][0]
        j=json.loads(z.read(n)); s=j["strategy"][list(j["strategy"])[0]]
        frames.append(pd.DataFrame(s["trades"]))
    t=pd.concat(frames, ignore_index=True)
    t["close_date"]=pd.to_datetime(t.close_date, utc=True)
    return t.sort_values("close_date").reset_index(drop=True)

for name,d in [("binance pool","/mnt/d/crypto-data/bt_bhist"),("okx pool on binance data","/mnt/d/crypto-data/bt_okxpool_bin")]:
    t=load(d)
    if name.startswith("binance"): t=t[t.close_date.dt.year==2025]
    p=t.groupby("pair").profit_abs.sum().sort_values()
    tot=p.sum()
    print("\n== %s ==  n=%d  net=%+.1f  coins=%d" % (name, len(t), tot, len(p)))
    print("  top5 win share %.0f%%  top10 win share %.0f%%" % (p.tail(5).sum()/tot*100, p.tail(10).sum()/tot*100))
    print("  worst 5:", ", ".join("%s %+.0f" % (k.replace('/USDT:USDT',''), v) for k,v in p.head(5).items()))
    print("  best 5 :", ", ".join("%s %+.0f" % (k.replace('/USDT:USDT',''), v) for k,v in p.tail(5).items()))
    print("  coins positive %.1f%%" % ((p>0).mean()*100))
