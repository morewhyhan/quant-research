import glob, json, zipfile

import pandas as pd

for p in sorted(glob.glob("/mnt/d/crypto-data/bt/*.zip")):
    with zipfile.ZipFile(p) as z:
        name = [n for n in z.namelist() if n.endswith(".json")][0]
        d = json.loads(z.read(name))
    tr = pd.DataFrame(d["strategy"][next(iter(d["strategy"]))]["trades"])
    tr["open"] = pd.to_datetime(tr["open_date"], utc=True)
    lo = tr[~tr["is_short"]].copy()
    print(p.split("/")[-1][:26], "longs", len(lo),
          "median dur(min)", round(float(lo["trade_duration"].median()), 1),
          "top pair share", round(float(lo["pair"].value_counts(normalize=True).iloc[0]) * 100, 1),
          "unique pairs", lo["pair"].nunique(),
          "same-pair consecutive <60min:",
          int((lo.groupby("pair")["open"].diff().dt.total_seconds().div(60) < 60).sum()))

sig = pd.read_feather("/mnt/d/crypto-data/sigval/sig_okx_2025_srv.ft")
print("\n2025 signals by side:", sig["side"].value_counts().to_dict())
print("2025 by tag:", sig["tag"].value_counts().head(6).to_dict())
