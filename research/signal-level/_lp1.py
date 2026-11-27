
import sqlite3, pandas as pd
con=sqlite3.connect("/tmp/lp.sqlite")
t=pd.read_sql("select * from trades where is_open=0 order by close_date",con)
t["close_profit_abs"]=pd.to_numeric(t.close_profit_abs,errors="coerce")
t["close_profit"]=pd.to_numeric(t.close_profit,errors="coerce")
for c in ["open_date","close_date"]:
    t[c]=pd.to_datetime(t[c],utc=True,format="mixed")
t["equity"]=288.74+t.close_profit_abs.cumsum()
print("已平仓 %d 笔  净 %+.2f  末权益 %.2f"%(len(t),t.close_profit_abs.sum(),t.equity.iloc[-1]))
i=t.equity.idxmax()
print("权益最高 %.2f @ %s (第 %d 笔)"%(t.equity.max(),t.loc[i,"close_date"],t.index.get_loc(i)+1))
print("距最高点回撤 %.2f (%.1f%%)"%(t.equity.iloc[-1]-t.equity.max(),(t.equity.iloc[-1]/t.equity.max()-1)*100))
print("峰值时累计盈利 %+.2f"%(t.close_profit_abs.loc[:i].sum()))
print()
print("== 峰值之后 ==")
p=t.loc[i:].iloc[1:]
print("笔数 %d 净 %+.2f"%(len(p),p.close_profit_abs.sum()))
for _,r in p.sort_values("close_profit_abs").head(12).iterrows():
    print("  %-26s %s %7.2f%% %8.2fU  %-22s stake %6.1f"%(
        r.pair, r.close_date.strftime("%m-%d %H:%M"), r.close_profit*100, r.close_profit_abs, r.exit_reason, r.stake_amount))
print()
print("== 按出场原因（峰值后） ==")
g=p.groupby("exit_reason").agg(n=("close_profit_abs","size"),net=("close_profit_abs","sum"),avg=("close_profit","mean"))
for k,r in g.sort_values("net").iterrows():
    print("  %-24s %3d 笔 %+9.2fU  均 %+6.2f%%"%(k,r.n,r.net,r.avg*100))
print()
print("== 每日 ==")
d=t.set_index("close_date").close_profit_abs.resample("1D").agg(["size","sum"])
for k,r in d.iterrows():
    if r["size"]>0: print("  %s %3d 笔 %+9.2f"%(k.strftime("%m-%d"),r["size"],r["sum"]))
print()
print("stake 均值 %.1f  权益均值 %.1f -> %.0f%%"%(pd.to_numeric(t.stake_amount).mean(),t.equity.mean(),pd.to_numeric(t.stake_amount).mean()/t.equity.mean()*100))
print("多单 %d 空单 %d"%( (t.is_short==0).sum(),(t.is_short==1).sum()))
