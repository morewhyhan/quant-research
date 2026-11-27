import pandas as pd
S="/mnt/d/crypto-data/sigval"
f=pd.read_feather(f"{S}/feat_okx_2025.ft")
f["entry_time"]=pd.to_datetime(f["entry_time"],utc=True)
m=pd.read_feather(f"{S}/mkt_okx_2025.ft")
m["hour_ts"]=pd.to_datetime(m["hour_ts"],utc=True)
print("m describe", float(m.br1.median()), len(m), m.hour_ts.min(), m.hour_ts.max())
j=pd.merge_asof(f.sort_values("entry_time"), m.sort_values("hour_ts"), left_on="entry_time", right_on="hour_ts", direction="backward", allow_exact_matches=False)
print("merged", float(j.br1.median()), len(j), j.hour_ts.min(), j.hour_ts.max())
print(j[["entry_time","hour_ts","br1","mkt1"]].head())
