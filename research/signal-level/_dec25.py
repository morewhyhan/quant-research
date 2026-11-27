
import pandas as pd, numpy as np
T=pd.read_feather("/mnt/d/crypto-data/bt_2025_f20/trades.feather")
T["m"]=pd.to_datetime(T.close_date).dt.month if "close_date" in T else pd.to_datetime(T["close_date"]).dt.month
def sim(f,months=None,cap=0.60):
    t=T if months is None else T[T.m.isin(months)]
    eq=1.0
    for r,m in zip(t.profit_ratio.values,t["mult"].values):
        eq*=(1+r*min(f*m,cap))
    return eq-1
print("2025 无地板：前 4 个月 vs 后 8 个月")
for f in (0.10,0.20,0.40):
    a=sim(f,[1,2,3,4]); b=sim(f,[5,6,7,8,9,10,11,12])
    print("f=%.2f  1-4月 %+6.0f%%   5-12月 %+5.0f%%   全年 %+6.0f%%"%(f,a*100,b*100,sim(f)*100))
print("\n各月笔数", T.groupby("m").size().to_dict())
# 每笔均值按月份
print("前4个月每笔均值 %.3f%% / 后8个月 %.3f%%"%(T[T.m.isin([1,2,3,4])].profit_ratio.mean()*100, T[~T.m.isin([1,2,3,4])].profit_ratio.mean()*100))
