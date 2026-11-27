
import zipfile,glob,json,sqlite3,pandas as pd,numpy as np
w198=set(json.load(open("/tmp/w198.json")))
z=sorted(glob.glob("/mnt/d/crypto-data/bt_v3live/*.zip"))[-1]
f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
b=pd.DataFrame(st["trades"]); b["r"]=b.profit_ratio*100
t=pd.read_sql("select * from trades where is_open=0",sqlite3.connect("/tmp/v3.sqlite")); t["r"]=t.close_profit*100
bc=b[b.pair.isin(w198)]; tc=t[t.pair.isin(w198)]
# per-coin means on shared coins
g1=tc.groupby("pair").r.agg(["size","mean"]); g2=bc.groupby("pair").r.agg(["size","mean"])
j=g1.join(g2,lsuffix="_live",rsuffix="_bt",how="inner")
print("shared coins traded by both: %d"%len(j))
print("mean of per-coin means: live %+.3f%%  bt %+.3f%%"%(j.mean_live.mean(),j.mean_bt.mean()))
print("median of per-coin means: live %+.3f%%  bt %+.3f%%"%(j.mean_live.median(),j.mean_bt.median()))
print("corr of per-coin means %.3f"%j.mean_live.corr(j.mean_bt))
print()
print("by exit reason (shared coins only):")
def reason(x,col):
    return x.groupby(col).r.agg(["size","mean"])
a=reason(tc,"exit_reason").rename(columns={"size":"n_live","mean":"live"})
bb=reason(bc,"exit_reason").rename(columns={"size":"n_bt","mean":"bt"})
print(a.join(bb,how="outer").round(3).to_string())
