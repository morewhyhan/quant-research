import pandas as pd
d = pd.read_feather("/mnt/d/crypto-data/sigval/sig_okx_2025_srv.ft")
print(list(d.columns))
print(d.head(3).T.to_string()[:1500])
