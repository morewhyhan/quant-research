
import sqlite3, pandas as pd
con=sqlite3.connect("/tmp/lp.sqlite")
t=pd.read_sql("select * from trades limit 3",con)
print(list(t.columns))
