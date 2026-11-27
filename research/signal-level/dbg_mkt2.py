import pandas as pd
S="/mnt/d/crypto-data/sigval"
for y in (2024,2025,2026):
    m=pd.read_feather(f"{S}/mkt_okx_{y}.ft")
    print(y, m.shape, float(m["br1"].median()), float(m["mkt1"].mean()), list(m.columns)[:4])
d=pd.read_feather(f"{S}/ds_okx.ft")
print(d.groupby("year")[["br1","mkt1"]].agg(["mean","median"]).round(4).to_string())
