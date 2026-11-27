
import sqlite3, os, pandas as pd
files=["/tmp/a1.sqlite","/tmp/a2.sqlite","/tmp/a3.sqlite"]
names=["v3_live(动态版)","f40scaled_live","kelly98_live"]
for db,nm in zip(files,names):
    if not os.path.exists(db): print(db,"missing"); continue
    try:
        con=sqlite3.connect(db)
        t=pd.read_sql("select pair,close_date,close_profit,close_profit_abs,exit_reason,stake_amount,is_short,is_open from trades order by close_date",con)
        con.close()
    except Exception as e:
        print(nm,"ERR",e); continue
    t["close_profit_abs"]=pd.to_numeric(t.close_profit_abs,errors="coerce")
    t["close_date"]=pd.to_datetime(t.close_date,utc=True,format="mixed")
    c=t.close_profit_abs.fillna(0); cum=c.cumsum(); i=cum.idxmax()
    print("="*66); print(nm, db)
    print("  平仓 %d 笔 未平 %d  区间 %s ~ %s"%(t.close_profit_abs.notna().sum(),(t.is_open==1).sum(),t.close_date.min().strftime("%Y-%m-%d"),t.close_date.max().strftime("%Y-%m-%d")))
    print("  累计盈亏: 当前 %+.2f | 最高 %+.2f @ %s (第%d笔) | 最低 %+.2f"%(cum.iloc[-1],cum.max(),t.loc[i,"close_date"].strftime("%Y-%m-%d %H:%M"),t.index.get_loc(i)+1,cum.min()))
    print("  从最高点回吐 %+.2f   (当前/最高 = %.0f%%)"%(cum.iloc[-1]-cum.max(),(cum.iloc[-1]/cum.max()*100) if cum.max()>0 else 0))
    print("  盈利单合计 +%.2f  亏损单合计 %.2f"%(c[c>0].sum(),c[c<0].sum()))
    m=c.groupby(t.close_date.dt.strftime("%Y-%m")).sum()
    print("  月度: "+"  ".join("%s %+.0f"%(k,v) for k,v in m.items()))
