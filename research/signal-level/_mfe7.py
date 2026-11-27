
import sqlite3,zipfile,json,pandas as pd,numpy as np
c=sqlite3.connect("/tmp/v3.sqlite"); t=pd.read_sql("select * from trades where is_open=0",c)
tr=t[t.exit_reason=="trailing_stop_loss"]
bins=[-25,-18,-12,-6,-2,0,1,2.5,3.5,5,8,25]
def hist(x,label):
    h=pd.cut(x*100,bins)
    print(label,len(x))
    print(h.value_counts().sort_index().to_string())
hist(tr.close_profit,"LIVE v3 trailing")
z="/mnt/d/crypto-data/bt_scaled_2026/backtest-result-2026-11-27_06-49-00.zip"
f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
b=pd.DataFrame(st["trades"]); b["od"]=pd.to_datetime(b.open_date,utc=True)
b=b[(b.od>="2026-07-07")&(b.od<"2026-11-15")]
hist(b.loc[b.exit_reason=="trailing_stop_loss","profit_ratio"],"F40 window trailing")
print("\nLIVE all exits:")
hist(t.close_profit,"LIVE all")
print("\nF40 window all exits:")
hist(b.profit_ratio,"F40 all")
