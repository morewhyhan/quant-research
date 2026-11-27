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
def monthly(t,start=1000.0):
    out=[]; eq=start
    for m,gg in t.groupby(t.cd.dt.to_period("M")):
        r=gg.profit_abs.sum()/eq; out.append((str(m),r*100,len(gg))); eq+=gg.profit_abs.sum()
    return out
def sumstat(t):
    pnl=t.profit_abs.values; eq=1000+np.cumsum(pnl); pk=np.maximum.accumulate(np.r_[1000,eq])
    return dict(n=len(t),ret=(pnl.sum()/1000)*100,dd=float((1-np.r_[1000,eq]/pk).max())*100,
                per=t.profit_ratio.mean()*100,win=(t.profit_ratio>0).mean()*100,
                pf=t.loc[t.profit_abs>0,'profit_abs'].sum()/abs(t.loc[t.profit_abs<0,'profit_abs'].sum()))
O="/mnt/d/crypto-data/bt_v3x"
print("== 2025")
for k in ["a25nl","a25lk"]:
    t=load(f"{O}/{k}"); s=sumstat(t)
    print("%-6s n=%d ret=%.1f%% dd=%.1f%% per=%.3f%% win=%.1f%% pf=%.3f"%(k,s["n"],s["ret"],s["dd"],s["per"],s["win"],s["pf"]))
    print("   ",["%s %+.1f%%"%(m[2:],r) for m,r,n in monthly(t) if m.startswith("2025")])
print("== 2026 (halves chained)")
for k in ["a26nl","a26lk"]:
    t1=load(f"{O}/{k}_H1"); t2=load(f"{O}/{k}_H2")
    s1=sumstat(t1); s2=sumstat(t2)
    tot=((1+s1["ret"]/100)*(1+s2["ret"]/100)-1)*100
    print("%-6s n=%d ret=%.1f%% (H1 %.1f%% x H2 %.1f%%) dd_h1=%.1f%% dd_h2=%.1f%% per=%.3f%% win=%.1f%% pf=%.3f"%(
        k,s1["n"]+s2["n"],tot,s1["ret"],s2["ret"],s1["dd"],s2["dd"],(s1["per"]+s2["per"])/2,(s1["win"]+s2["win"])/2,(s1["pf"]+s2["pf"])/2))
    print("   H1:",["%s %+.1f%%"%(m[2:],r) for m,r,n in monthly(t1)])
    print("   H2:",["%s %+.1f%%"%(m[2:],r) for m,r,n in monthly(t2)])
