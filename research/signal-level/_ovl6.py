
import zipfile,json,glob,sqlite3,pandas as pd
z=sorted(glob.glob("/mnt/d/crypto-data/bt_v3live/*.zip"))[-1]
f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
b=pd.DataFrame(st["trades"]); b["od"]=pd.to_datetime(b.open_date,utc=True)
t=pd.read_sql("select * from trades where is_open=0",sqlite3.connect("/tmp/v3.sqlite"))
t["od"]=pd.to_datetime(t.open_date,format="mixed",utc=True)
b["k"]=b.pair+"|"+b.od.dt.floor("5min").astype(str); t["k"]=t.pair+"|"+t.od.dt.floor("5min").astype(str)
m=t.merge(b[["k","profit_ratio","exit_reason"]],on="k",suffixes=("","_bt"))
m["d"]=m.profit_ratio-m.close_profit
print("matched %d  total gap %+.1f pp"%(len(m),m.d.sum()*100))
print("gap by reason:")
g=m.groupby("exit_reason").agg(n=("d","size"),gap_pp=("d",lambda s: s.sum()*100)).sort_values("gap_pp")
print(g.round(1).to_string())
print("\ntrades with |d|>5pp:", (m.d.abs()>0.05).sum(), "their gap sum %+.1f pp"%(m.loc[m.d.abs()>0.05,"d"].sum()*100))
print(m.loc[m.d.abs()>0.05,["pair","od","close_profit","profit_ratio","exit_reason"]].to_string())
