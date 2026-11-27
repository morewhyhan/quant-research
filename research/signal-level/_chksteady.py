import json,glob,os
import pandas as pd, numpy as np
fs=sorted(glob.glob("/mnt/d/crypto-data/bt_steady_m10/*.zip"),key=os.path.getmtime)
z=__import__("zipfile").ZipFile(fs[-1]); nm=[n for n in z.namelist() if n.endswith(".json") and "backtest-result" in n][0]
d=json.loads(z.read(nm)); s=list(d["strategy"].values())[0]
t=pd.DataFrame(s["trades"])
print("trades",len(t),"profit_abs sum %.2f"%t.profit_abs.sum())
eq=1000.0+t.profit_abs.sum()
print("月末权益（单独 1000 起该月）%.0f  月收益 %.2f%%"%(eq,eq/1000*100-100))
print("stake 均值 %.0f 最大 %.0f"%(t.stake_amount.mean(),t.stake_amount.max()))
exp=(t.stake_amount/ (1000+np.concatenate([[0],np.cumsum(t.profit_abs.values)[:-1]])))
print("实际单笔敞口 均值 %.1f%% 最大 %.1f%%"%(exp.mean()*100,exp.max()*100))
print("按 sim 预测 f=0.12 该月：")
pr=pd.read_pickle("/tmp/pp_2026.pkl"); pr["dt"]=pd.to_datetime(pr.close_timestamp,unit="ms")
m=pr[(pr.dt>="2026-10-01")&(pr.dt<"2026-11-01")]
print("sim 笔数",len(m), end=" ")
eq=1000*np.prod(1+np.minimum(0.12*m.mult.values,0.99)*m.profit_ratio.values); print("sim 月末 %.0f (%.1f%%)"%(eq,eq/10-100))
