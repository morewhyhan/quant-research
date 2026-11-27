import json, zipfile, glob, os, pandas as pd
def load(d):
    zips = sorted(glob.glob(d + "/*.zip"), key=os.path.getmtime)
    z = zipfile.ZipFile(zips[-1])
    name = [n for n in z.namelist() if n.endswith(".json") and "config" not in n][0]
    S = json.loads(z.read(name))["strategy"]
    return pd.DataFrame(S[list(S.keys())[0]]["trades"])
for d in ("/mnt/d/crypto-data/bt_replica_signals", "/mnt/d/crypto-data/bt_replica"):
    t = load(d)
    g = t.groupby(["enter_tag", "is_short"]).agg(n=("profit_ratio", "size"), mean=("profit_ratio", "mean"))
    print("==", d)
    print((g.assign(mean=(g["mean"] * 100).round(3))).to_string())
