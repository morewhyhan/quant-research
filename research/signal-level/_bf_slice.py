import json, os, sys
import pandas as pd
import pyarrow.feather as feather

POOL = json.load(open("/mnt/d/crypto-data/bin_pools_hist.json"))["pools"]
FUT = "/mnt/d/crypto-data/binance-um-5m/futures"
DST = "/mnt/d/crypto-data/bmfull"
lim = int(sys.argv[1]) if len(sys.argv) > 1 else 0

need = {}
for m, syms in POOL.items():
    for s in syms:
        need.setdefault(s, []).append(m)
for m in POOL:
    os.makedirs(os.path.join(DST, "M" + m, "futures"), exist_ok=True)
print("symbols needed", len(need), "months", len(POOL), flush=True)

items = sorted(need.items())
if lim: items = items[:lim]
for i, (s, mons) in enumerate(items):
    p = os.path.join(FUT, s + "_USDT_USDT-5m-futures.feather")
    if not os.path.exists(p):
        print("MISSING", s, flush=True); continue
    df = feather.read_table(p).to_pandas()
    df["date"] = pd.to_datetime(df["date"])
    for m in mons:
        y, mm = int(m[:4]), int(m[4:])
        lo = pd.Timestamp(year=y, month=mm, day=1, tz="UTC") - pd.Timedelta(days=3)
        hi = pd.Timestamp(year=y, month=mm, day=1, tz="UTC") + pd.offsets.MonthBegin(1, normalize=True) + pd.Timedelta(days=2)
        part = df[(df["date"] >= lo) & (df["date"] < hi)]
        if part.empty:
            print("EMPTY", s, m, flush=True); continue
        out = os.path.join(DST, "M" + m, "futures", s + "_USDT_USDT-5m-futures.feather")
        part.reset_index(drop=True).to_feather(out)
    if (i + 1) % 50 == 0:
        print("sliced", i + 1, "/", len(items), flush=True)
print("SLICE_DONE", flush=True)
