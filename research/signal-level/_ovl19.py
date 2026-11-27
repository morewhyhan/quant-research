
import sqlite3,pandas as pd
t=pd.read_sql("select * from trades where is_open=0 and exit_reason='force_exit'",sqlite3.connect("/tmp/v3.sqlite"))
t["cd"]=pd.to_datetime(t.close_date,format="mixed",utc=True)
t["od"]=pd.to_datetime(t.open_date,format="mixed",utc=True)
print(t[["pair","od","cd","close_profit","close_profit_abs"]].sort_values("cd").to_string())
print()
print("duplicate close seconds:", t.cd.dt.floor('s').duplicated().sum())
