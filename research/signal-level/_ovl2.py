
import zipfile,json,glob,sqlite3,pandas as pd,numpy as np
z=sorted(glob.glob("/mnt/d/crypto-data/bt_v3live/*.zip"))[-1]
f=zipfile.ZipFile(z)
d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
b=pd.DataFrame(st["trades"]); b["od"]=pd.to_datetime(b.open_date,utc=True)
c=sqlite3.connect("/tmp/v3.sqlite"); t=pd.read_sql("select * from trades where is_open=0",c)
t["od"]=pd.to_datetime(t.open_date,format="mixed",utc=True)
b["k"]=b.pair+"|"+b.od.dt.floor("5min").astype(str)
t["k"]=t.pair+"|"+t.od.dt.floor("5min").astype(str)
m=t.merge(b[["k","profit_ratio","exit_reason","stake_amount","close_date","open_date"]],on="k",suffixes=("_live","_bt"))
print("matched",len(m))
print("live mean %+.3f%%  bt mean %+.3f%%  corr %.3f"%(m.close_profit.mean()*100,m.profit_ratio.mean()*100,m.close_profit.corr(m.profit_ratio)))
print("live median %+.3f%%  bt median %+.3f%%"%(m.close_profit.median()*100,m.profit_ratio.median()*100))
print("\nby exit reason (live vs bt mean):")
print(m.groupby("exit_reason_live").agg(n=("close_profit","size"),live=("close_profit","mean"),bt=("profit_ratio","mean")).assign(live=lambda x:(x.live*100).round(2),bt=lambda x:(x.bt*100).round(2)).to_string())
# worst 10 diff
m["diff"]=m.close_profit - m.profit_ratio
print("\nworst diffs:")
print(m.nsmallest(10,"diff")[["pair","od","close_profit","profit_ratio","exit_reason_live","exit_reason_bt"]].to_string())
print("\nunmatched live mean %+.3f%% (n=%d)"%(t.loc[~t.k.isin(set(b.k)),"close_profit"].mean()*100,(~t.k.isin(set(b.k))).sum()))
print("unmatched bt mean %+.3f%% (n=%d)"%(b.loc[~b.k.isin(set(t.k)),"profit_ratio"].mean()*100,(~b.k.isin(set(t.k))).sum()))
