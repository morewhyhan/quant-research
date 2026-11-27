
import sqlite3,pandas as pd,numpy as np,zipfile,glob,json
t=pd.read_sql("select * from trades where is_open=0",sqlite3.connect("/tmp/v3.sqlite"))
t["cd"]=pd.to_datetime(t.close_date,format="mixed",utc=True)
t["od"]=pd.to_datetime(t.open_date,format="mixed",utc=True)
def frac(s):
    sec=s.dt.minute*60+s.dt.second
    return np.minimum(sec%300, 300-sec%300)   # distance to candle boundary in seconds
live=frac(t.cd)
z=sorted(glob.glob("/mnt/d/crypto-data/bt_v3live/*.zip"))[-1]
f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
def ft(o):
    if isinstance(o,dict):
        if "trades" in o and isinstance(o["trades"],list): return o["trades"]
        for v in o.values():
            x=ft(v)
            if x: return x
    return None
b=pd.DataFrame(ft(d)); b["cd"]=pd.to_datetime(b.close_date,utc=True)
bt=frac(b.cd)
print("distance to 5m boundary (seconds): median / p25 / p75")
for nm,s in (("LIVE",live),("REPLICA",bt)):
    print("%-8s med %6.0f  p25 %6.0f  p75 %6.0f   share>60s: %.1f%%  share>150s: %.1f%%"%(nm,s.median(),s.quantile(.25),s.quantile(.75),100*(s>60).mean(),100*(s>150).mean()))
print()
print("LIVE exits by exit_reason, share mid-candle (>150s):")
print(t.assign(mid=live>150).groupby("exit_reason").mid.agg(["size","mean"]).round(2).to_string())
