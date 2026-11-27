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
    t=pd.DataFrame(ft(d0))
    if len(t)==0: return t,z
    t["cd"]=pd.to_datetime(t.close_date); return t,z
def stat(t,start=1000.0):
    end=start+t.profit_abs.sum()
    pnl=t.profit_abs.values; eq=start+np.cumsum(pnl); pk=np.maximum.accumulate(np.r_[start,eq])
    dd=float((1-np.r_[start,eq]/pk).max())
    pf=t.loc[t.profit_abs>0,'profit_abs'].sum()/abs(t.loc[t.profit_abs<0,'profit_abs'].sum())
    return dict(n=len(t),end=end,ret=(end/start-1)*100,per=t.profit_ratio.mean()*100,
                win=(t.profit_ratio>0).mean()*100,pf=pf,dd=dd*100)
O="/mnt/d/crypto-data/bt_v3x"
res={}
for k in ["a25nl","a25lk"]:
    t,z=load(f"{O}/{k}"); res[k]=stat(t); res[k]["t"]=t
for k in ["a26nl","a26lk"]:
    t1,_=load(f"{O}/{k}_H1"); t2,_=load(f"{O}/{k}_H2")
    r1=stat(t1); r2=stat(t2)
    both=pd.concat([t1,t2]).sort_values("cd")
    r=stat(both)
    r["ret"]=((1+r1["ret"]/100)*(1+r2["ret"]/100)-1)*100
    r["end"]=1000*(1+r["ret"]/100); r["dd"]=max(r1["dd"],r2["dd"])
    r["t"]=both; r["h1"]=r1["ret"]; r["h2"]=r2["ret"]
    res[k]=r
for k,v in res.items():
    print("%-8s n=%4d 终值 %8.1f 收益 %8.1f%% 每笔 %+.3f%% 胜率 %.1f%% PF %.3f DD %.1f%%"%(
        k,v["n"],v["end"],v["ret"],v["per"],v["win"],v["pf"],v["dd"]), ("H1 %.1f%% H2 %.1f%%"%(v["h1"],v["h2"])) if "h1" in v else "")
print()
for k in ["a25nl","a25lk"]:
    t=res[k]["t"]; g=t.groupby(t.cd.dt.to_period("M")); eq=1000.0; out=[]
    for m,gg in g:
        r=gg.profit_abs.sum()/eq; out.append("%s %+.1f%%"%(str(m)[-2:],r*100)); eq+=gg.profit_abs.sum()
    print(k," ".join(out))
for k in ["a26nl","a26lk"]:
    t=res[k]["t"]; g=t.groupby(t.cd.dt.to_period("M")); eq=1000.0; out=[]
    for m,gg in g:
        r=gg.profit_abs.sum()/eq; out.append("%s %+.1f%%"%(str(m)[-2:],r*100)); eq+=gg.profit_abs.sum()
    print(k," ".join(out))
