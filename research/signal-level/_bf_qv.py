import os, sys, glob, json
import numpy as np, pandas as pd
import pyarrow.feather as feather

FUT = "/mnt/d/crypto-data/binance-um-5m/futures"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/mnt/d/crypto-data/bin_qv_hist.csv"
lim = int(sys.argv[1]) if len(sys.argv) > 1 else 0

files = sorted(glob.glob(os.path.join(FUT, "*_USDT_USDT-5m-futures.feather")))
if lim: files = files[:lim]
print("files", len(files), flush=True)

rows = []
for i, p in enumerate(files):
    sym = os.path.basename(p).replace("_USDT_USDT-5m-futures.feather", "")
    try:
        t = feather.read_table(p, columns=["date", "volume", "close"])
    except Exception as e:
        print("READFAIL", sym, e, flush=True); continue
    d = pd.to_datetime(t.column("date").to_numpy())
    v = np.asarray(t.column("volume").to_numpy(zero_copy_only=False), dtype="float64")
    c = np.asarray(t.column("close").to_numpy(zero_copy_only=False), dtype="float64")
    mon = d.values.astype("datetime64[M]")
    qv = pd.Series(v * c).groupby(mon).sum()
    bars = pd.Series(v).groupby(mon).size()
    for mm in qv.index:
        y, m = str(mm)[:4], str(mm)[5:7]
        rows.append((sym, y + m, float(qv[mm]), int(bars[mm])))
    if (i + 1) % 100 == 0:
        print("done", i + 1, flush=True)

df = pd.DataFrame(rows, columns=["symbol", "month", "quote_volume", "bars"])
df.to_csv(OUT, index=False)
print("WROTE", OUT, len(df), "months", df.month.min(), df.month.max(), flush=True)
