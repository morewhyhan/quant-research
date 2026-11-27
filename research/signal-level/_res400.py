import glob, json, os, zipfile, pandas as pd, numpy as np
base="/mnt/d/crypto-data/bt_fx"
rows=[]; missing=[]
for seg in sorted(os.listdir(base)):
    z=sorted(glob.glob(os.path.join(base,seg,"*.zip")))
    if not z: missing.append(seg); continue
    with zipfile.ZipFile(z[-1]) as f:
        d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    st=list(d["strategy"].values())[0]
    tr=pd.DataFrame(st["trades"]); tr["close_date"]=pd.to_datetime(tr["close_date"],utc=True)
    rows.append((seg,tr))
allt=pd.concat([r[1] for r in rows],ignore_index=True).sort_values("close_date")
print("missing:",missing,"sections",len(rows),"trades",len(allt),"stake_mean %.1f min %.1f max %.1f"%(allt.stake_amount.mean(),allt.stake_amount.min(),allt.stake_amount.max()))
def dd(eq):
    eq=np.asarray(eq,float); return (eq/np.maximum.accumulate(eq)-1).min()
for y in (2025,2026):
    t=allt[allt.close_date.dt.year==y]; eq=1000+np.cumsum(t.profit_abs.values)
    print("%d: %4d trades final %6.0f (%+6.1f%%) maxDD %5.1f%% win %.1f%% avg %+0.2f%% lowest %.0f"%(
        y,len(t),eq[-1],(eq[-1]/1000-1)*100,dd(eq)*100,(t.profit_abs>0).mean()*100,t.profit_ratio.mean()*100,eq.min()))
eq=1000+np.cumsum(allt.profit_abs.values)
print("2y chained: final %.0f (%+.1f%%) maxDD %.1f%% lowest %.0f"%(eq[-1],(eq[-1]/1000-1)*100,dd(eq)*100,eq.min()))
s=pd.Series(eq,index=allt.close_date.values); m=s.resample("1ME").last().dropna()
prev=np.concatenate(([1000.0],m.values[:-1]))
for d,v,p in zip(m.index,m.values,prev): print("  %s %6.0f %+7.1f%%"%(d.strftime("%Y-%m"),v,(v/p-1)*100))
