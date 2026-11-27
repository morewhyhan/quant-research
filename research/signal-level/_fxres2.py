import json,glob,os,zipfile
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
    eq=1000.0; out=[]; allT=[]
    for tg in tags:
        s,t=load(tg)
        r=s["profit_total_abs"]/eq
        out.append(f"{r*100:+.1f}")
        eq+=s["profit_total_abs"]
        if len(t): allT.append(t)
    t=pd.concat(allT)
    e=1000+np.cumsum(t.sort_values("close_timestamp").profit_abs.values)
    print(year,"逐月%:"," / ".join(out))
    print("  终值 %.0f  笔数 %d  胜率 %.1f%%  最差单笔 %.1f%%  平均仓 %.0f  最低权益 %.0f"%(
        eq,len(t),100*(t.profit_abs>0).mean(),t.profit_ratio.min()*100,t.stake_amount.mean(),e.min()))
