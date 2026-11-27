
import sqlite3,pandas as pd,numpy as np
c=sqlite3.connect("/tmp/v3.sqlite")
t=pd.read_sql("select * from trades where is_open=0",c)
tr=t[t.exit_reason=="trailing_stop_loss"].sort_values("close_profit")
print(tr.close_profit.describe())
print(np.round(np.percentile(tr.close_profit,[1,5,10,25,50,75,90,95,99])*100,2))
print("share |profit|<0.3%:", round(((tr.close_profit.abs()<0.003)).mean(),3))
print(tr[["pair","open_date","close_date","open_rate","close_rate","close_profit","min_rate","max_rate","stake_amount"]].head(12).to_string())
