import pandas as pd
for f in ["ctrl_bin_2025","ctrl_okx_2025","ctrl_okx_2026","ctrl_bin_2024"]:
    d=pd.read_feather(f"/mnt/d/crypto-data/sigval/{f}.ft")
    print(f, d.shape); print(d.columns.tolist()); print(d.head(2).to_string()[:600]); print()
