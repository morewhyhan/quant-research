import glob, json, os, zipfile, pandas as pd, numpy as np
base="/mnt/d/crypto-data/bt_fx200"
rows=[]
for seg in sorted(os.listdir(base)):
    z=sorted(glob.glob(os.path.join(base,seg,"*.zip")))
    if not z: print("MISSING",seg); continue
    z=z[-1]
    with zipfile.ZipFile(z) as f:
        name=[n for n in f.namelist() if n.endswith(".json") and "result" in n][0]
        d=json.loads(f.read(name))
    st=d["strategy"]
    tr=pd.DataFrame(st["trades"])
    tr["close_date"]=pd.to_datetime(tr["close_date"],utc=True)
    tr["open_date"]=pd.to_datetime(tr["open_date"],utc=True)
    rows.append((seg,tr,d["backtest_start"],d["backtest_end"]))
allt=pd.concat([r[1] for r in rows],ignore_index=True).sort_values("close_date")
print("sections:",len(rows),"trades:",len(allt))
print("profit_abs sum: %.2f  mean per trade %.4f"%(allt.profit_abs.sum(), allt.profit_abs.mean()))
def stats(eq):
    eq=np.asarray(eq,float); peak=np.maximum.accumulate(eq); dd=eq/peak-1
    return eq[-1], dd.min()
# 2025 vs 2026
for y in (2025,2026):
    t=allt[allt.close_date.dt.year==y]
    eq=1000+np.cumsum(t.profit_abs.values)
    f,dd=stats(eq)
    print("%d: %d trades  final %.0f  (%.1f%%)  maxDD %.1f%%  worst trade %.2f%%  winrate %.1f%%  avg %.2f%%"%(
        y,len(t),f,(f/1000-1)*100,dd*100,t.profit_ratio.min()*100,(t.profit_abs>0).mean()*100,t.profit_ratio.mean()*100))
eq=1000+np.cumsum(allt.profit_abs.values); f,dd=stats(eq)
print("2 years chained: final %.0f (%.1f%%) maxDD %.1f%% min eq %.0f"%(f,(f/1000-1)*100,dd*100,eq.min()))
# monthly chained
s=pd.Series(eq,index=allt.close_date.values)
m=s.resample("1ME").last().dropna()
prev=pd.Series([1000]).append(m.shift(1)).values
print("\nmonthly % change (chained):")
for d,v,p in zip(m.index,m.values,prev):
    print("  %s %+7.1f%%  eq %6.0f"%(d.strftime("%Y-%m"),(v/p-1)*100,v))
t=allt.copy(); t["m"]=t.close_date.dt.strftime("%Y-%m")
g=t.groupby("m").profit_abs.sum()
print("\nmonthly profit USDT:"); print(g.round(1).to_string())
