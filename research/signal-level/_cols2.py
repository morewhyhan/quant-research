import pandas as pd
d=pd.read_feather("/tmp/btc_okx_daily.feather")
print(d.columns.tolist()); print(d.head(3).to_string())
