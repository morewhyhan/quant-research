import json,glob,os,zipfile,io
import pandas as pd, numpy as np
O="/mnt/d/crypto-data/bt_v3m"
def load(tag):
    fs=sorted(glob.glob(os.path.join(O,tag,"*.zip")),key=os.path.getmtime)
    if not fs: return None
    z=zipfile.ZipFile(fs[-1])
    name=[n for n in z.namelist() if n.endswith(".json") and "backtest-result" in n][0]
    d=json.loads(z.read(name))
    st=d["strategy"]; s=list(st.values())[0]
    t=pd.DataFrame(s["trades"]) if s.get("trades") else pd.DataFrame()
    return dict(ret=s["profit_total"],n=s["total_trades"],wr=s["winrate"],dd=s["max_drawdown_account"],
                pf=s["profit_factor"],per=(t.profit_ratio.mean() if len(t) else 0),t=t)
def chain(tags,label):
    rows=[];eq=1.0
    for tg in tags:
        r=load(tg)
        if r is None: rows.append((tg,None)); continue
        eq*= (1+r["ret"]); rows.append((tg,r["ret"],r["n"],r["per"]))
    tot=eq-1
    ns=sum(x[2] for x in rows if x[1] is not None)
    print(f"== {label}: {tot*100:+.1f}%  笔数 {ns}")
    for x in rows:
        if x[1] is None: print(f"  {x[0]} MISSING"); continue
        print(f"  {x[0]} {x[1]*100:+7.2f}%  {x[2]:5d} 笔 每笔 {x[3]*100:+.3f}%")
    return tot,ns
t25,n25=chain([f"y25M{i:02d}" for i in range(1,13)],"2025 每月重排")
t26,n26=chain([f"y26M{i:02d}" for i in range(1,12)],"2026 每月重排")