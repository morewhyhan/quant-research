
import zipfile,json,glob,sqlite3,pandas as pd,numpy as np
pd.set_option("display.width",250)
z=sorted(glob.glob("/mnt/d/crypto-data/bt_v3live/*.zip"))[-1]
f=zipfile.ZipFile(z)
d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
b=pd.DataFrame(st["trades"]); b["od"]=pd.to_datetime(b.open_date,utc=True); b["cd"]=pd.to_datetime(b.close_date,utc=True)
c=sqlite3.connect("/tmp/v3.sqlite"); t=pd.read_sql("select * from trades where is_open=0",c)
t["od"]=pd.to_datetime(t.open_date,format="mixed",utc=True); t["cd"]=pd.to_datetime(t.close_date,format="mixed",utc=True)
b["k"]=b.pair+"|"+b.od.dt.floor("5min").astype(str); t["k"]=t.pair+"|"+t.od.dt.floor("5min").astype(str)
m=t.merge(b[["k","profit_ratio","close_date","close_rate","exit_reason"]],on="k",suffixes=("","_bt"))
tr=m[(m.exit_reason=="trailing_stop_loss")&(m.exit_reason_bt=="trailing_stop_loss")].copy()
tr["dur_live_h"]=(tr.cd-tr.od).dt.total_seconds()/3600
tr["dur_bt_h"]=(tr.close_date-tr.od).dt.total_seconds()/3600
tr["mfe_live"]=((tr.open_rate-tr.min_rate)/tr.open_rate*100)
tr["mfe_bt"]=((tr.open_rate-tr.min_rate)/tr.open_rate*100)
print(tr[["pair","od","dur_live_h","dur_bt_h","open_rate","close_rate","close_rate_bt","close_profit","profit_ratio","mfe_live"]].sort_values("close_profit").to_string())
print("\nmedian dur live %.2fh bt %.2fh"%((tr.dur_live_h).median(),(tr.dur_bt_h).median()))
print("median exit gap h: %.2f"%((tr.cd-tr.close_date).dt.total_seconds().median()/3600))
