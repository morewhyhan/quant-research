"""Record the in-trade path of every signal-level trade.

For each simulated trade we store, bar by bar, the profit at that bar's open and
the running MFE/MAE measured on already-closed bars.  That is exactly what a
live bot knows at that moment, so any rule built on it is implementable.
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

WARMUP = 400
FEE = signal_lab.BASE_FEE


def _stem(name: str) -> str:
    return f"{name.split('/')[0]}_USDT_USDT" if "/" in name else name


def btc_ret24(path: str, dates) -> pd.Series:
    btc = pd.read_feather(path)[["date", "close"]].sort_values("date")
    btc = btc.set_index("date")["close"].pct_change(288).shift(1)
    return btc.reindex(dates)


def run_pair(pair, df, ret24):
    state = signal_lab.prepare(df, ret24)
    sig, cols, n = state["sig"], state["cols"], len(df)
    events = [(i, "long", sig["tag"].iat[i]) for i in np.flatnonzero(sig["enter_long"].to_numpy())]
    events += [(i, "short", sig["tag"].iat[i]) for i in np.flatnonzero(sig["enter_short"].to_numpy())]
    events.sort()

    path_rows, fin_rows = [], []
    last_signal = {}
    tid = 0
    for i, side, tag in events:
        prev = last_signal.get(side)
        if prev is not None and i - prev < signal_lab.COOLDOWN_CANDLES:
            continue
        last_signal[side] = i
        buf = []
        signal_lab.PATH_BUF = buf
        tr = signal_lab.simulate_trade(pair, side, tag, i, cols, n)
        signal_lab.PATH_BUF = None
        if tr is None:
            continue
        gross = ((tr.entry_price - tr.exit_price) if side == "short"
                 else (tr.exit_price - tr.entry_price)) / tr.entry_price
        for minutes, profit, mfe, mae in buf:
            path_rows.append((tid, pair, side, tr.entry_time, minutes, profit, mfe, mae))
        fin_rows.append(dict(tid=tid, pair=pair, side=side, tag=tag,
                             entry_time=tr.entry_time, exit_time=tr.exit_time,
                             entry_price=tr.entry_price, exit_price=tr.exit_price,
                             atr_pct=tr.atr_pct, gross=gross, net=gross - 2 * FEE,
                             reason=tr.reason,
                             minutes=(tr.exit_time - tr.entry_time).total_seconds() / 60.0))
        tid += 1
    return path_rows, fin_rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--pairs", required=True)
    ap.add_argument("--start", required=True)
    ap.add_argument("--end", required=True)
    ap.add_argument("--year", required=True)
    ap.add_argument("--out-prefix", required=True)
    args = ap.parse_args()

    with open(args.pairs) as fh:
        pairs = [_stem(x) for x in json.load(fh)]
    start = pd.Timestamp(args.start, tz="UTC")
    end = pd.Timestamp(args.end, tz="UTC")
    warm = start - pd.Timedelta(minutes=5 * WARMUP)
    btc_path = os.path.join(args.data_dir, "BTC_USDT_USDT-5m-futures.feather")
    btc_full = btc_ret24(btc_path, pd.DatetimeIndex(pd.read_feather(btc_path)["date"]))

    paths, fins = [], []
    t0 = time.time()
    for k, stem in enumerate(pairs, 1):
        p = os.path.join(args.data_dir, f"{stem}-5m-futures.feather")
        if not os.path.exists(p):
            continue
        df = pd.read_feather(p)
        df = df[(df["date"] >= warm) & (df["date"] < end)].reset_index(drop=True)
        if len(df) < WARMUP + 600:
            continue
        pair = "/".join(stem.split("_")[:2]) + ":USDT"
        ret24 = btc_ret24(btc_path, pd.DatetimeIndex(df["date"]))
        pr, fr = run_pair(pair, df, ret24)
        paths.extend(pr)
        fins.extend(fr)
        if k % 20 == 0:
            print(f"[{k}/{len(pairs)}] {pair} bars={len(paths)} trades={len(fins)} "
                  f"{time.time() - t0:.0f}s", flush=True)

    pdf = pd.DataFrame(paths, columns=["tid", "pair", "side", "entry_time",
                                       "minutes", "profit", "mfe", "mae"])
    fdf = pd.DataFrame(fins)
    for c in ("minutes", "profit", "mfe", "mae"):
        pdf[c] = pdf[c].astype("float32")
    pdf.to_feather(f"{args.out_prefix}_path.ft")
    fdf.to_feather(f"{args.out_prefix}_sig.ft")
    print(f"year {args.year}: {len(fdf)} trades, {len(pdf)} bars -> {args.out_prefix}", flush=True)


if __name__ == "__main__":
    main()
