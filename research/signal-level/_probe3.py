import json,zipfile,glob,pandas as pd,io
z=sorted(glob.glob("/mnt/d/crypto-data/bt_fin_2026/*.zip"))[-1]
with zipfile.ZipFile(z) as f:
    d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
    print(list(d["strategy"].keys()))
    tr=d["strategy"].get("trades")
    print("trades", len(tr) if tr else None)
    wf=[n for n in f.namelist() if "wallet" in n][0]
    w=pd.read_feather(io.BytesIO(f.read(wf)))
print(w.shape); print(w.head(3)); print(w.columns.tolist())
