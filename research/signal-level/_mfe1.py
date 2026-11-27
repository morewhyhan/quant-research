
import sqlite3, pandas as pd
p="/tmp/v3.sqlite"
c=sqlite3.connect(p)
t=pd.read_sql("select * from trades where is_open=0",c)
t["od"]=pd.to_datetime(t.open_date,format="mixed",utc=True)
t["cd"]=pd.to_datetime(t.close_date,format="mixed",utc=True)
tr=t[t.exit_reason=="trailing_stop_loss"]
print("n trailing",len(tr))
for side in (1,0):
    x=tr[tr.is_short==side]
    if len(x)==0: continue
    # for short: best price = min_rate ; for long: max_rate
    best = x.min_rate if side==1 else x.max_rate
    fp = (x.open_rate-best)/x.open_rate*100 if side==1 else (best-x.open_rate)/x.open_rate*100
    print("short" if side==1 else "long", len(x), "exit mean %.3f%%"%x.close_profit.mean(),
          "MFE mean %.2f%%"%(fp.mean() if side==1 else fp.mean()), "MFE med %.2f%%"%fp.median(),
          "giveback mean %.2f pp"%((fp - x.close_profit*100).mean()))
print("--- all trades MFE by exit reason ---")
for r,g in t.groupby("exit_reason"):
    best = g.min_rate.where(g.is_short==1, g.max_rate)
    mfe = ((g.open_rate-best)/g.open_rate*100).where(g.is_short==1, (best-g.open_rate)/g.open_rate*100)
    print("%-22s n=%3d exit %+.2f%% MFE %+.2f%%"%(r,len(g),g.close_profit.mean()*100,mfe.mean()))
