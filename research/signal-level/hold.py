"""Fixed-horizon entry alpha: buy/short at the signal, exit after h minutes.

Separates entry-timing alpha from the exit engine. Same code path used for
random-time entries, so the two are directly comparable.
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

HORIZONS = (6, 12, 24, 48, 96)  # candles: 30m, 1h, 2h, 4h, 8h
FEE = 0.001


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--venue", default="okx")
    ap.add_argument("--start", default="2025-01-01")
    ap.add_argument("--end", default="2026-01-01")
    ap.add_argument("--pairs", default="")
    ap.add_argument("--source", default="signal", choices=["signal", "random"])
    ap.add_argument("--spacing", type=int, default=576)
    ap.add_argument("--short-share", type=float, default=0.95)
    ap.add_argument("--seed", type=int, default=11)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    data_dir, btc_name = VENUE_DIRS[args.venue]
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
        cols, sig = state["cols"], state["sig"]
        n = len(df)
        first = int(np.flatnonzero(df["date"] >= start)[0])

        if args.source == "signal":
            events = [(i, "long", sig["tag"].iat[i]) for i in np.flatnonzero(sig["enter_long"].to_numpy())]
            events += [(i, "short", sig["tag"].iat[i]) for i in np.flatnonzero(sig["enter_short"].to_numpy())]
            events.sort()
            keep, last = [], {}
            for i, side, tag in events:
                prev = last.get(side)
                if prev is not None and i - prev < signal_lab.COOLDOWN_CANDLES:
                    continue
                last[side] = i
                if i >= first:
                    keep.append((i, side, tag))
            events = keep
        else:
            events = []
            for i in range(first, n - 10, args.spacing):
                side = "short" if rng.random() < args.short_share else "long"
                events.append((int(i), side, "random"))

        op, cl, hi, lo = cols["open"], cols["close"], cols["high"], cols["low"]
        for i, side, tag in events:
            j0 = i + 1
            if j0 + max(HORIZONS) >= n:
                continue
            entry = float(op[j0])
            rec = {
                "pair": pair,
                "side": side,
                "tag": tag,
                "entry_time": pd.Timestamp(cols["date"][j0]),
                "entry_price": entry,
                "atr_pct": float(cols["atr"][i]),
            }
            for h in HORIZONS:
                px = float(cl[j0 + h])
                gross = (entry - px) / entry if side == "short" else (px - entry) / entry
                rec[f"h{h}"] = gross - FEE
            end_h = j0 + max(HORIZONS)
            hi_h = float(np.max(hi[j0:end_h + 1]))
            lo_h = float(np.min(lo[j0:end_h + 1]))
            if side == "short":
                rec["mfe"] = (entry - lo_h) / entry
                rec["mae"] = (entry - hi_h) / entry
            else:
                rec["mfe"] = (hi_h - entry) / entry
                rec["mae"] = (entry - lo_h) / entry
            rows.append(rec)
        print(f"[{k}/{len(pairs)}] {pair}: cumulative {len(rows)}", flush=True)

    out = pd.DataFrame(rows)
    os.makedirs(os.path.dirname(out_path := args.out), exist_ok=True)
    out.to_feather(out_path)
    print(f"saved {len(out)} rows -> {out_path} ({time.time() - t0:.0f}s)")


if __name__ == "__main__":
    main()
