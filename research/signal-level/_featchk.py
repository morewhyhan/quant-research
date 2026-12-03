import pandas as pd
f=pd.read_feather("/mnt/d/crypto-data/coin_feat.ft")
print(f.groupby("month").agg(n=("coin","size"),qv=("qv30","median")).to_string())
