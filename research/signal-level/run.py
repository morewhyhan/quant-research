"""Run the signal-level backtest over a pair set and a window."""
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

VENUE_DIRS = {
    "okx": ("/mnt/d/crypto-data/align/okx/futures", "BTC_USDT_USDT-5m-futures.feather"),
    "bin": ("/mnt/d/crypto-data/binance-um-5m/futures", "BTC_USDT_USDT-5m-futures.feather"),
}
WARMUP = 400


def _to_stem(name: str) -> str:
    if "/" not in name:
        return name
    base = name.split("/")[0]
    return f"{base}_USDT_USDT"


def btc_ret24(path: str, dates: pd.DatetimeIndex) -> pd.Series:
    btc = pd.read_feather(path)[["date", "close"]].sort_values("date")
    btc = btc.set_index("date")["close"].pct_change(288).shift(1)
    return btc.reindex(dates)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--venue", default="okx")
    ap.add_argument("--start", default="2025-01-01")
    ap.add_argument("--end", default="2026-01-01")
    ap.add_argument("--mode", default="independent")
    ap.add_argument("--pairs", default="")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--out", required=True)
    ap.add_argument("--data-dir", default="")
    ap.add_argument("--btc-name", default="BTC_USDT_USDT-5m-futures.feather")
    args = ap.parse_args()

    data_dir, btc_name = VENUE_DIRS[args.venue]
    if args.data_dir:
        data_dir, btc_name = args.data_dir, args.btc_name
    if args.pairs:
        with open(args.pairs) as fh:
            pairs = json.load(fh)
    else:
        pairs = sorted(
            x.replace("-5m-futures.feather", "")
            for x in os.listdir(data_dir)
            if x.endswith("-5m-futures.feather")
        )
    pairs = [_to_stem(x) for x in pairs]
    if args.limit:
        pairs = pairs[: args.limit]

    start = pd.Timestamp(args.start, tz="UTC")
    end = pd.Timestamp(args.end, tz="UTC")
    warm = start - pd.Timedelta(minutes=5 * WARMUP)

    all_rows = []
    t0 = time.time()
    for k, stem in enumerate(pairs, 1):
        path = os.path.join(data_dir, f"{stem}-5m-futures.feather")
        if not os.path.exists(path):
            print(f"[skip] {stem}: no file", flush=True)
            continue
        df = pd.read_feather(path)
        df = df[(df["date"] >= warm) & (df["date"] < end)].reset_index(drop=True)
        if len(df) < WARMUP + 600:
            print(f"[skip] {stem}: {len(df)} candles", flush=True)
            continue
        pair = "/".join(stem.split("_")[:2]) + ":USDT"
        ret24 = btc_ret24(os.path.join(data_dir, btc_name), pd.DatetimeIndex(df["date"]))
        rows = signal_lab.run_pair(pair, df, ret24, mode=args.mode)
        # keep only trades opened inside the requested window
        rows = [r for r in rows if pd.Timestamp(r["entry_time"]) >= start]
        all_rows.extend(rows)
        print(
            f"[{k}/{len(pairs)}] {pair}: {len(rows)} signals  "
            f"ev={np.mean([r['net'] for r in rows]) * 100:.3f}%"
            if rows
            else f"[{k}/{len(pairs)}] {pair}: 0 signals",
            flush=True,
        )

    df = pd.DataFrame(all_rows)
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    df.to_feather(args.out)
    print(f"\nsaved {len(df)} signals -> {args.out}  ({time.time() - t0:.0f}s)")


if __name__ == "__main__":
    main()
