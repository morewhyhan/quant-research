import zipfile,pandas as pd,io,glob
z=sorted(glob.glob("/mnt/d/crypto-data/bt_scaled_2026/*.zip"))[-1]
f=zipfile.ZipFile(z)
for n in f.namelist():
    if "wallet" in n:
        d=pd.read_feather(io.BytesIO(f.read(n)))
        print(n, d.columns.tolist(), d.shape)
        print(d.head(2).to_string())
