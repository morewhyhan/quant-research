"""Random-entry control: same exit engine, entries at random times.

Answers the question "is the entry signal worth anything, or would any short
held by this exit logic have produced the same result?"
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import signal_lab  # noqa: E402
from run import VENUE_DIRS, WARMUP, _to_stem, btc_ret24  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--venue", default="okx")
    ap.add_argument("--start", default="2025-01-01")
    ap.add_argument("--end", default="2026-01-01")
    ap.add_argument("--pairs", default="")
    ap.add_argument("--spacing", type=int, default=576, help="min candles between random entries")
    ap.add_argument("--short-share", type=float, default=0.95)
    ap.add_argument("--seed", type=int, default=11)
    ap.add_argument("--out", required=True)
    ap.add_argument("--data-dir", default="")
    ap.add_argument("--btc-name", default="BTC_USDT_USDT-5m-futures.feather")
    args = ap.parse_args()

    data_dir, btc_name = VENUE_DIRS[args.venue]
    if args.data_dir:
        data_dir, btc_name = args.data_dir, args.btc_name
    with open(args.pairs) as fh:
        pairs = [_to_stem(x) for x in json.load(fh)]

    start = pd.Timestamp(args.start, tz="UTC")
    end = pd.Timestamp(args.end, tz="UTC")
    warm = start - pd.Timedelta(minutes=5 * WARMUP)
    rng = np.random.default_rng(args.seed)

    rows = []
    t0 = time.time()
    for k, stem in enumerate(pairs, 1):
        path = os.path.join(data_dir, f"{stem}-5m-futures.feather")
        if not os.path.exists(path):
            continue
        df = pd.read_feather(path)
        df = df[(df["date"] >= warm) & (df["date"] < end)].reset_index(drop=True)
        if len(df) < WARMUP + 600:
            continue
        pair = "/".join(stem.split("_")[:2]) + ":USDT"
        ret24 = btc_ret24(os.path.join(data_dir, btc_name), pd.DatetimeIndex(df["date"]))
        state = signal_lab.prepare(df, ret24)
        cols = state["cols"]
        n = len(df)
        first = int(np.flatnonzero(df["date"] >= start)[0])
        picks = np.arange(first, n - 10, args.spacing)
        for i in picks:
            side = "short" if rng.random() < args.short_share else "long"
            tr = signal_lab.simulate_trade(pair, side, "random", int(i), cols, n)
            if tr is None:
                continue
            rows.append(signal_lab.to_row(pair, tr, signal_lab.BASE_FEE))
        print(f"[{k}/{len(pairs)}] {pair}: cumulative {len(rows)}", flush=True)

    out = pd.DataFrame(rows)
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    out.to_feather(args.out)
    print(f"saved {len(out)} random trades -> {args.out} ({time.time() - t0:.0f}s)")


if __name__ == "__main__":
    main()
