import pandas as pd
d=pd.read_csv("/mnt/d/crypto-data/coin_pnl_both.csv")
print(d.columns.tolist()); print(d.head(3).to_string())