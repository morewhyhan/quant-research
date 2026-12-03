import os, glob, csv, sys
import pandas as pd
FUT = "/mnt/d/crypto-data/binance-um-5m/futures"
OUT = "/mnt/d/crypto-data/bin_monthly_qv.csv"
START = pd.Timestamp("2024-11-01", tz="UTC")
END = pd.Timestamp("2026-01-01", tz="UTC")
fs = sorted(glob.glob(os.path.join(FUT, "*.feather")))
print("files", len(fs), flush=True)
rows = []
for i, p in enumerate(fs, 1):
    base = os.path.basename(p)[:-len("-5m-futures.feather")]
    sym = base.replace("_USDT_USDT", "")
    try:
        df = pd.read_feather(p, columns=["date", "close", "volume"])
    except Exception as e:
        print("ERR read", base, e, flush=True)
        continue
    df = df[(df["date"] >= START) & (df["date"] < END)]
    if df.empty:
        continue
    months = df["date"].dt.strftime("%Y%m")
    qv = (df["volume"] * df["close"]).groupby(months).sum()
    cnt = df["date"].groupby(months).size()
    for m, v in qv.items():
        rows.append((sym, m, float(v), int(cnt[m])))
    if i % 100 == 0:
        print("done", i, flush=True)
with open(OUT, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["symbol", "month", "quote_volume", "bars"])
    w.writerows(rows)
print("WROTE", OUT, len(rows), flush=True)
