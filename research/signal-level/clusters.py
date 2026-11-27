"""Is the portfolio's advantage the 'first signal of a cluster' effect?"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

FILES = {
    "2022": "/mnt/d/crypto-data/sigval/sig_bin_2022_ind.ft",
    "2024": "/mnt/d/crypto-data/sigval/sig_bin_2024_ind.ft",
    "2025okx": "/mnt/d/crypto-data/sigval/sig_okx_2025_ind_v2.ft",
    "2025bin": "/mnt/d/crypto-data/sigval/sig_bin_2025_ind_v2.ft",
    "2026": "/mnt/d/crypto-data/sigval/sig_bin_2026_ind.ft",
}


def main() -> None:
    for label, path in FILES.items():
        df = pd.read_feather(path)
        df["entry_time"] = pd.to_datetime(df["entry_time"], utc=True)
        df = df.sort_values(["pair", "side", "entry_time"])
        gap = df.groupby(["pair", "side"])["entry_time"].diff().dt.total_seconds().div(300)
        df["gap_candles"] = gap.fillna(1e9)
        df["bucket"] = pd.cut(
            df["gap_candles"],
            [-1, 6, 12, 48, 288, 1e8],
            labels=["<=6", "7-12", "13-48", "49-288", ">288 (fresh)"],
        )
        tab = df.groupby("bucket", observed=True)["net"].agg(["count", "mean", "median"]).round(5)
        tab["mean_pct"] = (tab["mean"] * 100).round(3)
        print(f"== {label}: n={len(df)}")
        print(tab[["count", "mean_pct", "median"]].to_string())
        fresh = df[df["bucket"] == ">288 (fresh)"]
        print(f"fresh share {len(fresh)/len(df)*100:.1f}%  fresh mean {fresh['net'].mean()*100:+.3f}%  "
              f"rest mean {df[df['bucket']!='>288 (fresh)']['net'].mean()*100:+.3f}%")
        print()


if __name__ == "__main__":
    main()
