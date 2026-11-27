
import sqlite3,pandas as pd,numpy as np
t=pd.read_sql("select * from trades where is_open=0 and exit_reason='trailing_stop_loss'",sqlite3.connect("/tmp/v3.sqlite"))
t["r"]=t.close_profit*100
bad=t[t.r<-10].copy()
print("live trailing disasters: n=%d mean %.2f"%(len(bad),bad.r.mean()))
print(bad[["pair","open_date","close_date","open_rate","close_rate","min_rate","max_rate","r"]].to_string())
