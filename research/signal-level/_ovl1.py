
import zipfile,json,glob,sqlite3,pandas as pd,numpy as np
z=sorted(glob.glob("/mnt/d/crypto-data/bt_v3live/*.zip"))[-1]
print(z)
f=zipfile.ZipFile(z)
d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
b=pd.DataFrame(st["trades"])
b["od"]=pd.to_datetime(b.open_date,utc=True)
b["cd"]=pd.to_datetime(b.close_date,utc=True)
c=sqlite3.connect("/tmp/v3.sqlite"); t=pd.read_sql("select * from trades where is_open=0",c)
t["od"]=pd.to_datetime(t.open_date,format="mixed",utc=True); t["cd"]=pd.to_datetime(t.close_date,format="mixed",utc=True)
print("replica n=%d  live n=%d"%(len(b),len(t)))
print("replica mean %+.3f%%  live mean %+.3f%%"%(b.profit_ratio.mean()*100,t.close_profit.mean()*100))
# match by pair and open time within 20 min
bs=set(zip(b.pair, b.od.dt.floor("5min")))
hit=0
for p,o in zip(t.pair,t.od.dt.floor("5min")):
    if (p,o) in bs: hit+=1
print("live trades matched by (pair,5min): %d/%d = %.1f%%"%(hit,len(t),100*hit/len(t)))
# reverse
ts=set(zip(t.pair,t.od.dt.floor("5min")))
hit2=sum(1 for p,o in zip(b.pair,b.od.dt.floor("5min")) if (p,o) in ts)
print("replica trades matched: %d/%d = %.1f%%"%(hit2,len(b),100*hit2/len(b)))
print("\nreplica pairs",b.pair.nunique(),"live pairs",t.pair.nunique())
print("pairs in live not in replica:", sorted(set(t.pair)-set(b.pair))[:20])
print("pairs in replica not in live:", sorted(set(b.pair)-set(t.pair))[:20])
