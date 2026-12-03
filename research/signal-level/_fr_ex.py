import glob, os, zipfile, json
import pandas as pd

def load(d, y2025=True):
    frames=[]
    for dd in sorted(glob.glob(d+"/M*")):
        zs=sorted(glob.glob(dd+"/backtest-result-*.zip"), key=os.path.getmtime)
        if not zs: continue
        z=zipfile.ZipFile(zs[-1]); n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x and "meta" not in x][0]
        j=json.loads(z.read(n)); s=j["strategy"][list(j["strategy"])[0]]
        frames.append(pd.DataFrame(s["trades"]))
    t=pd.concat(frames, ignore_index=True); t["close_date"]=pd.to_datetime(t.close_date, utc=True)
    if y2025: t=t[t.close_date.dt.year==2025]
    return t

for name,d in [("binance pool","/mnt/d/crypto-data/bt_bhist"),("okx pool / binance data","/mnt/d/crypto-data/bt_okxpool_bin")]:
    t=load(d)
    g=t.groupby("exit_reason").agg(n=("profit_abs","size"), pnl=("profit_abs","sum"), ev=("profit_ratio","mean"))
    g["ev"]*=100
    print("\n== %s == n=%d" % (name, len(t)))
    print(g.sort_values("pnl").round(1).to_string())
    print("worst single %.1f%%  trades <=-13%%: %d" % (t.profit_ratio.min()*100, (t.profit_ratio<=-0.13).sum()))
