
import json,zipfile,glob,pandas as pd
w198=set(json.load(open("/tmp/w198.json")))
w200=set(json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/live-replica/config.json"))["exchange"]["pair_whitelist"])
z=sorted(glob.glob("/mnt/d/crypto-data/bt_v3live/*.zip"))[-1]
f=zipfile.ZipFile(z); import json as J
d=J.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
b=pd.DataFrame(st["trades"])
b["g"]=b.pair.map(lambda p:"both" if p in w198 else "only200")
print(b.groupby("g").agg(n=("profit_ratio","size"),mean_pct=("profit_ratio",lambda s:s.mean()*100),med=("profit_ratio",lambda s:s.median()*100),tot=("profit_abs","sum")).round(2).to_string())
