
import sqlite3,pandas as pd
t=pd.read_sql("select id,pair,open_date,close_date from trades where is_open=0",sqlite3.connect("/tmp/v3.sqlite"))
t["od"]=pd.to_datetime(t.open_date,format="mixed",utc=True)
x=t[t.pair=="AKE/USDT:USDT"].sort_values("od")
print(x.tail(6).to_string())
