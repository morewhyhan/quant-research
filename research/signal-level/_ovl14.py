
import sqlite3,pandas as pd
t=pd.read_sql("select * from trades where is_open=0 and exit_reason='trailing_stop_loss'",sqlite3.connect("/tmp/v3.sqlite"))
c=["pair","is_short","open_rate","close_rate","min_rate","max_rate","close_profit","close_profit_abs","stake_amount","amount","fee_open","fee_close","leverage","open_date","close_date"]
print(t[c].head(8).to_string())
print()
print(t[c].tail(5).to_string())
