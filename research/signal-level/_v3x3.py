import zipfile,json,glob,os
import pandas as pd,numpy as np
def load(d):
    z=sorted(glob.glob(d+"/backtest-result-*.zip"),key=os.path.getmtime)[-1]
    f=zipfile.ZipFile(z); d0=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    def ft(o):
        if isinstance(o,dict):
            if "trades" in o and isinstance(o["trades"],list): return o["trades"]
            for v in o.values():
                x=ft(v)
                if x: return x
    t=pd.DataFrame(ft(d0)); t["cd"]=pd.to_datetime(t.close_date); return t
t=load("/mnt/d/crypto-data/bt_v3x/a25lk136")
pnl=t.profit_abs.values; eq=1000+np.cumsum(pnl); pk=np.maximum.accumulate(np.r_[1000,eq])
print("n=%d ret=%.1f%% dd=%.1f%% per=%.3f%% win=%.1f%% pf=%.3f"%(len(t),pnl.sum()/10,float((1-np.r_[1000,eq]/pk).max())*100,
 t.profit_ratio.mean()*100,(t.profit_ratio>0).mean()*100,t.loc[t.profit_abs>0,'profit_abs'].sum()/abs(t.loc[t.profit_abs<0,'profit_abs'].sum())))
eq=1000.0; out=[]
for m,gg in t.groupby(t.cd.dt.to_period("M")):
    r=gg.profit_abs.sum()/eq; out.append("%s %+.1f%%"%(m[2:],r*100)); eq+=gg.profit_abs.sum()
print(" ".join(out))
