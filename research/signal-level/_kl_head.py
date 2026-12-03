import pandas as pd
d=pd.read_csv("/mnt/d/crypto-data/kl_compare.csv")
print(d.columns.tolist()); print(len(d))
print(d.head(3).to_string())
