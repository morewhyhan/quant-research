import json, zipfile, glob, os, pandas as pd, numpy as np

def load(d):
    zips = sorted(glob.glob(d + "/*.zip"), key=os.path.getmtime)
    z = zipfile.ZipFile(zips[-1])
    name = [n for n in z.namelist() if n.endswith(".json") and "config" not in n][0]
    S = json.loads(z.read(name))["strategy"]
    S = S[list(S.keys())[0]]
    df = pd.DataFrame(S["trades"])
    df["open_ts"] = pd.to_datetime(df.open_timestamp, unit="ms", utc=True).dt.tz_localize(None)
    df["close_ts"] = pd.to_datetime(df.close_timestamp, unit="ms", utc=True).dt.tz_localize(None)
    return df, S

sig, _ = load("/mnt/d/crypto-data/bt_replica_signals")
bt1, _ = load("/mnt/d/crypto-data/bt_replica")
live = pd.read_csv("/tmp/live_trades.csv")
live["open_ts"] = pd.to_datetime(live.open_date)
live["close_ts"] = pd.to_datetime(live.close_date)
live["is_short"] = live.is_short.astype(int)

print("bt1 side:", bt1.is_short.value_counts().to_dict())
print("sig side:", sig.is_short.value_counts().to_dict())
print("live side:", live.is_short.value_counts().to_dict())

def nearest(df, row, minutes, same_side=True):
    c = df[(df.pair == row.pair) & (df.open_ts >= row.open_ts - pd.Timedelta(minutes=minutes)) &
           (df.open_ts <= row.open_ts + pd.Timedelta(minutes=minutes))]
    if same_side:
        c = c[c.is_short == row.is_short]
    if len(c) == 0:
        return None
    return c.iloc[(c.open_ts - row.open_ts).abs().argmin()]

for tol in (0, 5, 10, 30, 120):
    hit = sum(1 for _, r in live.iterrows() if nearest(sig, r, tol) is not None)
    print("live->signal match within %3d min: %d/%d" % (tol, hit, len(live)))
for tol in (0, 5, 10, 30):
    hit = sum(1 for _, r in live.iterrows() if nearest(bt1, r, tol) is not None)
    print("live->bt1    match within %3d min: %d/%d" % (tol, hit, len(live)))

print("\noffsets for best matches (live matched to signal, tolerance 10m):")
offs = []
for _, r in live.iterrows():
    s = nearest(sig, r, 10)
    if s is not None:
        offs.append((r.open_ts - s.open_ts).total_seconds() / 60)
print(pd.Series(offs).value_counts().head(10).to_dict())
