import glob, os, zipfile, json, pandas as pd, numpy as np
base="/mnt/d/crypto-data/bt_width"
def load(v):
    frames=[]
    for d in sorted(glob.glob(os.path.join(base,v+"_M*"))):
        zs=sorted(glob.glob(os.path.join(d,"backtest-result-*.zip")),key=os.path.getmtime)
        if not zs: print("miss",d); continue
        z=zipfile.ZipFile(zs[-1]); name=[n for n in z.namelist() if n.endswith(".json") and "config" not in n][0]
        j=json.loads(z.read(name)); st=j["strategy"][list(j["strategy"])[0]]
        frames.append(pd.DataFrame(st["trades"]))
    t=pd.concat(frames,ignore_index=True); t["close_date"]=pd.to_datetime(t.close_date,utc=True)
    return t.sort_values("close_date")
for v in ["w100"]:
    t=load(v); eq=1000+t.profit_abs.cumsum(); dd=(eq/eq.cummax()-1).min()
    print(v,"n",len(t),"final %.0f"%eq.iloc[-1],"ret %+.1f%%"%((eq.iloc[-1]/1000-1)*100),"dd %.1f%%"%(dd*100),"ev %+.3f%%"%(t.profit_ratio.mean()*100),"win %.1f%%"%((t.profit_abs>0).mean()*100),"coins",t.pair.nunique())
