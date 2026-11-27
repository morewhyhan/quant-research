"""Sweep time-stop policies over the same signal set.

A time stop is the one exit lever that is purely ex-ante: it needs nothing but
the clock.  We replay the identical entry signals under each policy so the only
thing that changes is when a losing trade is given up on.
"""
from __future__ import annotations

import json
import os
import sys
import time

import numpy as np
import pandas as pd

import signal_lab as L
from run import btc_ret24  # reuse the BTC gate builder

S = "/mnt/d/crypto-data/sigval"
DATA = "/mnt/c/Users/why/Desktop/ft_userdata/user_data/data"
DIRS = {2024: "okx_2024", 2025: "okx_2025_full_server_archive", 2026: "okx_2026_combined"}
WIN = {2024: ("2024-01-01", "2025-01-01"), 2025: ("2025-01-01", "2026-01-01"),
       2026: ("2026-01-05", "2026-10-20")}
POLICIES = {
    "base": None,
    "cut2h": {"after": 120, "thr": 0.0},
    "cut4h": {"after": 240, "thr": 0.0},
    "cut8h": {"after": 480, "thr": 0.0},
    "cut4h-3pct": {"after": 240, "thr": -0.03},
    "cut2h+8h": {"after": 120, "thr": -0.05},
}


def run_pair(pair, state, policy):
    sig, cols, n = state["sig"], state["cols"], state["n"]
    events = [(i, "long", sig["tag"].iat[i]) for i in np.flatnonzero(sig["enter_long"].to_numpy())]
    events += [(i, "short", sig["tag"].iat[i]) for i in np.flatnonzero(sig["enter_short"].to_numpy())]
    events.sort()
    L.CUT = policy
    rows, last = [], {}
    for i, side, tag in events:
        prev = last.get(side)
        if prev is not None and i - prev < L.COOLDOWN_CANDLES:
            continue
        last[side] = i
        tr = L.simulate_trade(pair, side, tag, i, cols, n)
        if tr is not None:
            rows.append(L.to_row(pair, tr, L.BASE_FEE))
    return rows


def main() -> None:
    years = [int(a) for a in sys.argv[1:]] or [2025, 2026]
    out = {}
    for year in years:
        pairs = json.load(open(f"{S}/pairs_okx_{year}_srv.json"))
        d = f"{DATA}/{DIRS[year]}/futures"
        start = pd.Timestamp(WIN[year][0], tz="UTC")
        end = pd.Timestamp(WIN[year][1], tz="UTC")
        acc = {k: [] for k in POLICIES}
        t0 = time.time()
        for k, pair in enumerate(pairs, 1):
            stem = pair.split("/")[0] + "_USDT_USDT"
            p = os.path.join(d, f"{stem}-5m-futures.feather")
            if not os.path.exists(p):
                continue
            df = pd.read_feather(p)
            df = df[(df["date"] >= start - pd.Timedelta(minutes=5 * 3000)) & (df["date"] < end)]
            df = df.reset_index(drop=True)
            if len(df) < 3200:
                continue
            ret24 = btc_ret24(os.path.join(d, "BTC_USDT_USDT-5m-futures.feather"),
                              pd.DatetimeIndex(df["date"]))
            state = L.prepare(df, ret24)
            state["n"] = len(df)
            for name, pol in POLICIES.items():
                rows = run_pair(pair, state, pol)
                acc[name].extend(r for r in rows if pd.Timestamp(r["entry_time"]) >= start)
            if k % 40 == 0:
                print(f"  [{year} {k}/{len(pairs)}] {time.time()-t0:.0f}s", flush=True)
        for name in POLICIES:
            dfr = pd.DataFrame(acc[name])
            dfr.to_feather(f"{S}/cut_{name}_{year}.ft")
            out[f"{name}_{year}"] = len(dfr)
        print(f"{year} done {time.time()-t0:.0f}s {out}", flush=True)
    print("ALLDONE")


if __name__ == "__main__":
    main()
