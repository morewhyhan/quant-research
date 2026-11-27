"""Compare the signals the portfolio actually traded with the ones it skipped."""
from __future__ import annotations

import sys

import pandas as pd

SIG = "/mnt/d/crypto-data/sigval/sig_okx_2025_ind_v2.ft"
FT = "/mnt/d/crypto-data/sigval/ft_okx_2025.csv"


def main() -> None:
    sig = pd.read_feather(SIG)
    sig["entry_time"] = pd.to_datetime(sig["entry_time"], utc=True)
    ft = pd.read_csv(FT)
    ft["open_date"] = pd.to_datetime(ft["open_date"], utc=True)

    # same-side duplicate filter used by the independent mode
    traded = set(zip(ft["pair"], ft["open_date"]))
    key = list(zip(sig["pair"], sig["entry_time"]))
    sig["traded"] = [k in traded for k in key]

    # also mark signals within 6 candles *before* a traded one (shadowed by dedupe)
    print(sig.groupby("traded")["net"].agg(["count", "mean", "median", "std", "sum"]).round(5).to_string())
    print()
    print("share of signals traded: %.1f%%" % (100 * sig["traded"].mean()))
    for side, sub in sig.groupby("side"):
        print(side, sub.groupby("traded")["net"].agg(["count", "mean"]).round(5).to_string())
    print()
    reason = sig.groupby(["traded", "reason"])["net"].agg(["count", "mean"]).round(5)
    print(reason.to_string())
    print()
    both = sig.groupby(sig["entry_time"].dt.strftime("%Y-%m"))["traded"].agg(["count", "mean"]).round(3)
    print(both.to_string())


if __name__ == "__main__":
    main()
