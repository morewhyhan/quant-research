import pandas as pd
s=[]
for f in ["path_okx_2025_sig","path_okx_2026_sig"]:
    d=pd.read_feather(f"/mnt/d/crypto-data/sigval/{f}.ft"); d["entry_time"]=pd.to_datetime(d.entry_time,utc=True); s.append(d)
s=pd.concat(s,ignore_index=True)
t=s.groupby(s.entry_time.dt.strftime("%Y-%m")).agg(n=("net","size"),coins=("pair","nunique"),ev=("net","mean"))
t["ev"]*=100
print(t.round(3).to_string())
