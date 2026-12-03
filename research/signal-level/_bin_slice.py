import json, os
import pandas as pd
POOL = json.load(open("/mnt/d/crypto-data/bin_pools_2025.json"))["pools"]
FUT = "/mnt/d/crypto-data/binance-um-5m/futures"
DST = "/mnt/d/crypto-data/bm25"
need = {}
for m, syms in POOL.items():
    for s in syms:
        need.setdefault(s, []).append(m)
for m in POOL:
    os.makedirs(os.path.join(DST, "M" + m[4:], "futures"), exist_ok=True)
print("symbols needed", len(need), flush=True)
done = 0
for s, mons in need.items():
    p = os.path.join(FUT, f"{s}_USDT_USDT-5m-futures.feather")
    if not os.path.exists(p):
        print("MISSING", s, flush=True)
        continue
    df = pd.read_feather(p)
    for m in mons:
        y, mm = int(m[:4]), int(m[4:])
        lo = pd.Timestamp(year=y, month=mm, day=1, tz="UTC") - pd.Timedelta(days=3)
        hi = (pd.Timestamp(year=y, month=mm, day=1, tz="UTC") + pd.offsets.MonthBegin(1, normalize=True)) + pd.Timedelta(days=2)
        part = df[(df["date"] >= lo) & (df["date"] < hi)]
        if part.empty:
            print("EMPTY", s, m, flush=True)
            continue
        out = os.path.join(DST, "M" + m[4:], "futures", f"{s}_USDT_USDT-5m-futures.feather")
        part.reset_index(drop=True).to_feather(out)
    done += 1
    if done % 50 == 0:
        print("sliced", done, flush=True)
print("SLICE_DONE", len(need), flush=True)
