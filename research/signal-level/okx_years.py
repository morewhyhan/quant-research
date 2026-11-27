"""Build OKX-only yearly universes: no cap, server-style pool.

Two variants per year:
  *_all.json : every pair with >=2000 five-minute bars inside the window
  *_srv.json : same, but restricted to the live server whitelist
               (config-2x2-fixed.json, 198 pairs, StaticPairList)
"""
from __future__ import annotations

import json
import os

import pandas as pd

ROOT = "/mnt/c/Users/why/Desktop/ft_userdata/user_data/data"
DIRS = {2024: "okx_2024", 2025: "okx_2025_full_server_archive", 2026: "okx_2026_combined"}
OUT = "/mnt/d/crypto-data/sigval/pairs_okx_{}_{}.json"
SRV = "/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/v26-study/config-2x2-fixed.json"
WINDOWS = {
    2024: (pd.Timestamp("2024-01-02", tz="UTC"), pd.Timestamp("2024-12-31 23:00", tz="UTC")),
    2025: (pd.Timestamp("2025-01-05", tz="UTC"), pd.Timestamp("2025-12-31 23:00", tz="UTC")),
    2026: (pd.Timestamp("2026-01-05", tz="UTC"), pd.Timestamp("2026-10-20", tz="UTC")),
}
MIN_BARS = 2000


def main() -> None:
    server = set(json.load(open(SRV))["exchange"]["pair_whitelist"])
    for year, dirname in DIRS.items():
        lo, hi = WINDOWS[year]
        d = os.path.join(ROOT, dirname, "futures")
        rows = []
        for f in sorted(os.listdir(d)):
            if not f.endswith("-5m-futures.feather"):
                continue
            stem = f.replace("-5m-futures.feather", "")
            pair = "/".join(stem.split("_")[:2]) + ":USDT"
            df = pd.read_feather(os.path.join(d, f), columns=["date"])
            ts = df["date"]
            n = int(((ts >= lo) & (ts <= hi)).sum())
            if n < MIN_BARS:
                continue
            rows.append({"pair": pair, "n": n, "first": str(ts.min())[:16], "last": str(ts.max())[:16]})
        allp = sorted(rows, key=lambda r: -r["n"])
        srvp = [r for r in allp if r["pair"] in server]
        for tag, lst in (("all", allp), ("srv", srvp)):
            json.dump([r["pair"] for r in lst], open(OUT.format(year, tag), "w"), indent=0)
        absent = sorted(p for p in server if p not in {r["pair"] for r in allp})
        print(f"{year}: all={len(allp)}  srv={len(srvp)}  server-whitelist-missing-data={len(absent)}")
        print("   srv minus top120 sample:", [r["pair"] for r in srvp[:3]], "...", [r["pair"] for r in srvp[-2:]])
        if absent:
            print("   absent:", ", ".join(a.split("/")[0] for a in absent[:12]))


if __name__ == "__main__":
    main()
