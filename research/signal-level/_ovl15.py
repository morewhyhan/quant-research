
import sqlite3,pandas as pd,numpy as np,zipfile,glob,json
t=pd.read_sql("select * from trades where is_open=0",sqlite3.connect("/tmp/v3.sqlite")); t["r"]=t.close_profit*100
tr=t[t.exit_reason=="trailing_stop_loss"].copy()
print("LIVE trailing n=%d  mean %+.3f  med %+.3f  sum %+.1fpp"%(len(tr),tr.r.mean(),tr.r.median(),tr.r.sum()))
b1=pd.cut(tr.r,[-99,-10,-3,0,1,2,2.5,3,4,99])
print(tr.groupby(b1,observed=True).size().to_string())
print("count<0: %d   count<-10: %d"%( (tr.r<0).sum(), (tr.r<-10).sum()))
print()
z=sorted(glob.glob("/mnt/d/crypto-data/bt_v3live/*.zip"))[-1]
f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
def find_trades(o):
    if isinstance(o,dict):
        if "trades" in o and isinstance(o["trades"],list): return o["trades"]
        for v in o.values():
            r=find_trades(v)
            if r: return r
    return None
b=pd.DataFrame(find_trades(d)); b["r"]=b.profit_ratio*100
bt=b[b.exit_reason=="trailing_stop_loss"].copy()
print("REPLICA trailing n=%d  mean %+.3f  med %+.3f  sum %+.1fpp"%(len(bt),bt.r.mean(),bt.r.median(),bt.r.sum()))
b2=pd.cut(bt.r,[-99,-10,-3,0,1,2,2.5,3,4,99])
print(bt.groupby(b2,observed=True).size().to_string())
print("count<0: %d   count<-10: %d"%((bt.r<0).sum(),(bt.r<-10).sum()))
