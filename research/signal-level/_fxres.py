import json,glob,os,zipfile,subprocess
import pandas as pd, numpy as np
O="/mnt/d/crypto-data/bt_fx"
def load(tag):
    fs=sorted(glob.glob(f"{O}/{tag}/*.zip"),key=os.path.getmtime)
    if not fs: return None
    z=zipfile.ZipFile(fs[-1]); nm=[n for n in z.namelist() if n.endswith(".json") and "backtest-result" in n][0]
    d=json.loads(z.read(nm)); s=list(d["strategy"].values())[0]
    t=pd.DataFrame(s["trades"]) if s.get("trades") else pd.DataFrame()
    return s,t
for year,tags in [("2025",[f"y25M{i:02d}" for i in range(1,13)]),("2026",[f"y26M{i:02d}" for i in range(1,12)])]:
    eq=1000.0; rows=[]; allT=[]
    for tg in tags:
        r=load(tg)
        if r is None: rows.append((tg,None)); continue
        s,t=r
        pnl=s["profit_total_abs"]; rows.append((tg,pnl,len(t),t.stake_amount.mean() if len(t) else 0))
        eq+=pnl
        if len(t): allT.append(t)
    print(f"== {year} 固定 400：终值 {eq:.0f} ({eq/1000-1:+.1%})  笔数 {sum(x[2] for x in rows if x[1] is not None)}")
    for x in rows:
        if x[1] is None: print(f"  {x[0]} MISSING"); continue
        print(f"  {x[0]} {x[1]:+8.1f} USDT  {x[2]:4d} 笔  均仓 {x[3]:.0f}")
    if allT:
        t=pd.concat(allT).sort_values("close_timestamp")
        # equity path with fixed stake: profit_abs already computed at 400 base
        e=1000+np.cumsum(t.profit_abs.values)
        peak=np.maximum.accumulate(e); dd=(e/peak-1).min()
        print(f"  权益最低 {e.min():.0f}  最大回撤 {dd:.1%}  胜率 {100*(t.profit_abs>0).mean():.1f}%  均仓 {t.stake_amount.mean():.0f}")
