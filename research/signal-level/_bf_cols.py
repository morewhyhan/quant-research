import pandas as pd
t=pd.read_csv("/mnt/d/crypto-data/bt_bhist/trades.csv.gz",nrows=3)
print(t.columns.tolist())
print(t.head(2).to_string())
