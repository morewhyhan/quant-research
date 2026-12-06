import json, zipfile, glob
import pandas as pd, numpy as np
z = sorted(glob.glob("/mnt/d/crypto-data/bt_nfi_all/backtest-result-*.zip"))[-1]
with zipfile.ZipFile(z) as zf:
    name=[n for n in zf.namelist() if n.endswith(".json") and "meta" not in n][0]
    s=json.loads(zf.read(name))["strategy"]["NostalgiaForInfinityV56"]
t=pd.DataFrame(s["trades"])
for c in ("open_date","close_date"): t[c]=pd.to_datetime(t[c],utc=True)
t=t.sort_values("open_date").reset_index(drop=True)
ev=[]
for i,r in t.iterrows():
    ev.append((r.open_date,0,i)); ev.append((r.close_date,1,i))
ev.sort(key=lambda x:(x[0],x[1]))

def sim(frac):
    eq=1000.0; holding={}; per_year={}; eq_path=[]
    for ts,k,i in ev:
        if k==0:
            if len(holding)>=5: continue
            st = 200.0 if frac is None else min(frac*eq, eq/ max(1,(5-len(holding))))
            holding[i]=st
        else:
            if i not in holding: continue
            st=holding.pop(i); pnl=st*t.at[i,"profit_ratio"]; eq+=pnl
            y=t.at[i,"close_date"].year
            d=per_year.setdefault(y,{"pnl":0.0,"n":0,"eq0":eq-pnl})
            d["pnl"]+=pnl; d["n"]+=1
            eq_path.append((t.at[i,"close_date"],eq))
    return eq,per_year

for frac,label in ((None,"fixed 200"),(0.20,"20% of equity"),(0.10,"10% of equity")):
    eq,py_=sim(frac)
    print("==",label,"end %.0f  x%.2f"%(eq,eq/1000))
    for y in sorted(py_):
        d=py_[y]
        print("   %d n=%4d pnl %8.1f  ret %7.1f%%"%(y,d["n"],d["pnl"],d["pnl"]/d["eq0"]*100))
