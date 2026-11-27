
import sqlite3,pandas as pd,zipfile,glob,json
def load(z):
    f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
    def ft(o):
        if isinstance(o,dict):
            if "trades" in o and isinstance(o["trades"],list): return o["trades"]
            for v in o.values():
                x=ft(v)
                if x: return x
        return None
    b=pd.DataFrame(ft(d)); b["r"]=b.profit_ratio*100; return b
a=load(sorted(glob.glob("/mnt/d/crypto-data/bt_v3live/*.zip"))[-1])
c=load(sorted(glob.glob("/mnt/d/crypto-data/bt_v3close/*.zip"))[-1])
t=pd.read_sql("select * from trades where is_open=0",sqlite3.connect("/tmp/v3.sqlite")); t["r"]=t.close_profit*100
rows=[]
for nm,x in (("LIVE",t),("REPLICA",a),("CLOSEONLY",c)):
    s=x.groupby("exit_reason").r.agg(n="size",m="mean"); s["n"]=s.n/len(x)*100
    rows.append((nm,len(x),x.r.mean(),x.r.median(),s))
out=pd.concat({nm:s for nm,_,_,_,s in rows},axis=1)
print(out.round(2).to_string())
print()
for nm,n,mean,med,s in rows: print("%-9s n=%3d mean %+.3f med %+.3f"%(nm,n,mean,med))
