
import pandas as pd, numpy as np
T=pd.read_feather("/mnt/d/crypto-data/bt_month/dyn_trades.feather")
T=T.sort_values("close_date").reset_index(drop=True)  # 月份内顺序已保留
print("n",len(T),"months",T.month.unique())
def run(f):
    eq=1000.0; path=[]; ex=[]
    for r,m in zip(T.profit_ratio.values,T.mult.values):
        e=min(f*m,0.60)
        pnl=r*eq*e
        eq+=pnl; path.append(eq); ex.append(e)
    p=np.array(path); dd=(1-p/np.maximum.accumulate(p)).max()
    return eq, dd, np.mean(ex), np.median(ex), p
print("f    终值   回撤   平均敞口 中位敞口")
for f in (0.08,0.10,0.12,0.16,0.20,0.25,0.30,0.40,0.50):
    eq,dd,me,md,_=run(f)
    print("%.2f %6.0f %6.1f%%  %5.1f%%  %5.1f%%"%(f,eq,dd*100,me*100,md*100))
