
import sqlite3,pandas as pd,numpy as np,zipfile,glob,json
t=pd.read_sql("select * from trades where is_open=0",sqlite3.connect("/tmp/v3.sqlite")); t["r"]=t.close_profit*100
tr=t[t.exit_reason=="trailing_stop_loss"].copy()
tr["mfe"]=np.where(tr.is_short==1,(tr.open_rate-tr.min_rate)/tr.open_rate*100,(tr.max_rate-tr.open_rate)/tr.open_rate*100)
tr["move"]=np.where(tr.is_short==1,(tr.open_rate-tr.close_rate)/tr.open_rate*100,(tr.close_rate-tr.open_rate)/tr.open_rate*100)
print("LIVE trailing n=%d" % len(tr))
print("  mfe mean %.2f  close-rate move mean %.3f  close_profit mean %.3f"%(tr.mfe.mean(),tr.move.mean(),tr.r.mean()))
print("  move dist:"); print(tr.move.describe().round(3).to_string())
for c in ["stop_loss_pct","initial_stop_loss_pct","leverage"]:
    if c in tr.columns:
        print("  %s: %s"%(c, tr[c].describe().round(4).to_dict()))
print()
z=sorted(glob.glob("/mnt/d/crypto-data/bt_v3live/*.zip"))[-1]
f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k][0]][0]]
b=pd.DataFrame(st["trades"]); b["r"]=b.profit_ratio*100
bt=b[b.exit_reason=="trailing_stop_loss"].copy()
bt["mfe"]=np.where(bt.is_short,(bt.open_rate-b.min_rate)/bt.open_rate*100,(bt.max_rate-bt.open_rate)/bt.open_rate*100)
print("REPLICA trailing n=%d  mfe mean %.2f  exit mean %.3f"%(len(bt),bt.mfe.mean(),bt.r.mean()))
print(bt.r.describe().round(3).to_string())
