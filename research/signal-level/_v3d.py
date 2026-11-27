
import sqlite3, pandas as pd
pd.set_option("display.width",200)
con=sqlite3.connect("/tmp/a1.sqlite")
t=pd.read_sql("select * from trades where is_open=0 order by close_date",con)
t["close_profit_abs"]=pd.to_numeric(t.close_profit_abs,errors="coerce")
t["stake_amount"]=pd.to_numeric(t.stake_amount,errors="coerce")
t["close_date"]=pd.to_datetime(t.close_date,utc=True,format="mixed")
t["open_date"]=pd.to_datetime(t.open_date,utc=True,format="mixed")
t["cum"]=t.close_profit_abs.cumsum()
i=t.cum.idxmax()
print("峰值 %+.2f @ %s"%(t.cum.max(),t.loc[i,"close_date"]))
p=t.loc[i:].iloc[1:]
print("峰值后 %d 笔 净 %+.2f"%(len(p),p.close_profit_abs.sum()))
print()
print("== 峰值后 按出场原因 ==")
g=p.groupby("exit_reason").agg(n=("close_profit_abs","size"),net=("close_profit_abs","sum"),avg=("close_profit","mean"))
for k,r in g.sort_values("net").iterrows():
    print("  %-24s %3d 笔 %+9.2f  均 %+6.2f%%"%(k,r.n,r.net,r.avg*100))
print()
print("== 峰值后 最差 12 笔 ==")
for _,r in p.nsmallest(12,"close_profit_abs").iterrows():
    print("  %-24s %s %7.2f%% %8.2f  %-20s stake %6.1f"%(r.pair,r.close_date.strftime("%m-%d %H:%M"),r.close_profit*100,r.close_profit_abs,r.exit_reason,r.stake_amount))
print()
print("== 峰值后 每日 ==")
d=p.set_index("close_date").close_profit_abs.resample("1D").agg(["size","sum"])
for k,r in d.iterrows():
    if r["size"]>0: print("  %s %3d 笔 %+9.2f"%(k.strftime("%m-%d"),r["size"],r["sum"]))
print()
print("峰值前 stake 均值 %.1f  峰值后 %.1f"%(t.loc[:i].stake_amount.mean(),p.stake_amount.mean()))
print("空单 %d 多单 %d"%( (t.is_short==1).sum(),(t.is_short==0).sum()))
print("峰值后 空单净 %+.2f 多单净 %+.2f"%(p.loc[p.is_short==1,"close_profit_abs"].sum(),p.loc[p.is_short==0,"close_profit_abs"].sum()))
