
import sqlite3,pandas as pd,numpy as np
t=pd.read_sql("select * from trades where is_open=0",sqlite3.connect("/tmp/v3.sqlite")); t["r"]=t.close_profit*100
tr=t[t.exit_reason=="trailing_stop_loss"].copy()
tr["mfe"]=np.where(tr.is_short==1,(tr.open_rate-tr.min_rate)/tr.open_rate*100,(tr.max_rate-tr.open_rate)/tr.open_rate*100)
b=pd.cut(tr.mfe,[-99,0.5,1,2,3,4,5,99])
print(tr.groupby(b,observed=True).agg(n=("r","size"),exit_pct=("r","mean")).round(3).to_string())
print()
print("exit pct dist:"); print(tr.r.describe().round(3).to_string())
print()
print("giveback = mfe - exit:"); print((tr.mfe-tr.r).describe().round(3).to_string())
print()
print(tr[["pair","open_date","mfe","r"]].sort_values("mfe",ascending=False).head(10).to_string())
