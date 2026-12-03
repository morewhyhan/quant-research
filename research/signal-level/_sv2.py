import pandas as pd
for f in ["ds_okx","path_okx_2025_sig","path_okx_2026_sig"]:
    d=pd.read_feather(f"/mnt/d/crypto-data/sigval/{f}.ft")
    print("==",f,d.shape); print(d.columns.tolist())
    print(d.head(2).to_string()[:500])
    for c in ("pair","tag"):
        if c in d: print(c,"nunique",d[c].nunique())
    print()
