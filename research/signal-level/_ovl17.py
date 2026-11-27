
import sqlite3,pandas as pd,numpy as np,zipfile,glob,json
t=pd.read_sql("select * from trades where is_open=0",sqlite3.connect("/tmp/v3.sqlite")); t["r"]=t.close_profit*100
z=sorted(glob.glob("/mnt/d/crypto-data/bt_v3live/*.zip"))[-1]
f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
def ft(o):
    if isinstance(o,dict):
        if "trades" in o and isinstance(o["trades"],list): return o["trades"]
        for v in o.values():
            x=ft(v)
            if x: return x
    return None
b=pd.DataFrame(ft(d)); b["r"]=b.profit_ratio*100
a=t.groupby("exit_reason").r.agg(n_live="size",live="mean")
c=b.groupby("exit_reason").r.agg(n_bt="size",bt="mean")
m=a.join(c,how="outer").fillna(0)
m["share_live"]=m.n_live/len(t)*100; m["share_bt"]=m.n_bt/len(b)*100
m["contrib_live"]=m.n_live/len(t)*m.live; m["contrib_bt"]=m.n_bt/len(b)*m.bt
print(m.round(2).sort_values("share_live",ascending=False).to_string())
print()
print("totals: live mean %+.3f (n=%d)  bt mean %+.3f (n=%d)"%(t.r.mean(),len(t),b.r.mean(),len(b)))
