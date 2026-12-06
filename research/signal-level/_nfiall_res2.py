import json, zipfile, glob
import pandas as pd, numpy as np
z = sorted(glob.glob("/mnt/d/crypto-data/bt_nfi_all/backtest-result-*.zip"))[-1]
with zipfile.ZipFile(z) as zf:
    name=[n for n in zf.namelist() if n.endswith(".json") and "meta" not in n][0]
    s=json.loads(zf.read(name))["strategy"]["NostalgiaForInfinityV56"]
t=pd.DataFrame(s["trades"])
for c in ("open_date","close_date"): t[c]=pd.to_datetime(t[c],utc=True)
t=t.sort_values("open_date").reset_index(drop=True)
t["y"]=t.open_date.dt.year
print("== per-year EV t-stat ==")
for y,g in t.groupby("y"):
    m=g.profit_ratio.mean(); sd=g.profit_ratio.std(); n=len(g)
    print(y, n, "avg %.4f%%"%(m*100), "sd %.3f%%"%(sd*100), "t=%.2f"%(m/(sd/np.sqrt(n))))
print()
print("== fixed 200 vs 20%% of equity (5 slots, approx) ==")
def sim(frac):
    eq=1000.0; open_pos=[]; out={}
    for i,r in t.iterrows():
        open_pos=[p for p in open_pos if p[0]>r.open_date]
        if len(open_pos)>=5: continue
        stake=min(frac*eq, eq) if frac else 200.0
        open_pos.append((r.close_date, stake, r.profit_ratio, r.open_date.year))
    # replay sorted by close to accumulate equity chronologically
    eq=1000.0; open_pos=[]; pnl_by_year={}
    events=[]
    for i,r in t.iterrows():
        events.append((r.open_date,"o",i))
        events.append((r.close_date,"c",i))
    events.sort()
    holding={}
    for ts,kind,i in events:
        r=t.loc[i]
        if kind=="o":
            if len(holding)>=5: continue
            stake = 200.0 if not frac else min(frac*eq, eq)
            holding[i]=stake
        else:
            if i not in holding: continue
            pnl=holding.pop(i)*r.profit_ratio
            eq+=pnl
            pnl_by_year[r.close_date.year]=pnl_by_year.get(r.close_date.year,0)+pnl
    return eq,pnl_by_year
for frac in (None,0.20,0.10):
    e,py=sim(frac)
    print("frac",frac,"end %.0f"%e, "ret %.1f%%"%((e/1000-1)*100))
    yo=1000.0
    for y in sorted(py):
        print("   ",y,"pnl %.1f"%py[y],"ret_on_start %.1f%%"%(py[y]/yo*100))
        yo+=py[y]
