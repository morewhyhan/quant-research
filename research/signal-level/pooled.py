"""Pooled signal-level statistics across years, plus MFE capture."""
from __future__ import annotations

import numpy as np
import pandas as pd

FILES = [
    ("2021", "/mnt/d/crypto-data/sigval/sig_bin_2021_ind.ft"),
    ("2022", "/mnt/d/crypto-data/sigval/sig_bin_2022_ind.ft"),
    ("2023", "/mnt/d/crypto-data/sigval/sig_bin_2023_ind.ft"),
    ("2024", "/mnt/d/crypto-data/sigval/sig_bin_2024_ind.ft"),
    ("2025bin", "/mnt/d/crypto-data/sigval/sig_bin_2025_ind_v2.ft"),
    ("2025okx", "/mnt/d/crypto-data/sigval/sig_okx_2025_ind_v2.ft"),
    ("2026", "/mnt/d/crypto-data/sigval/sig_bin_2026_ind.ft"),
]


def main() -> None:
    frames = []
    for label, path in FILES:
        df = pd.read_feather(path)
        df["entry_time"] = pd.to_datetime(df["entry_time"], utc=True)
        df["year"] = label
        frames.append(df)
    df = pd.concat(frames, ignore_index=True)
    x = df["net"].to_numpy()
    print(f"pooled n={len(x)}  mean={x.mean()*100:+.4f}%  median={np.median(x)*100:+.4f}%  "
          f"sd={x.std(ddof=1)*100:.3f}%  PF={x[x>0].sum()/abs(x[x<0].sum()):.3f}  "
          f"win={(x>0).mean()*100:.2f}%")
    print(f"gross mean={df['gross'].mean()*100:+.4f}%  (round-trip cost {2*0.05:.2f}%)")
    q = np.percentile(x, [1, 5, 25, 50, 75, 95, 99])
    print("net quantiles %:", " ".join(f"{v*100:+.2f}" for v in q))
    skew = ((x - x.mean()) ** 3).mean() / x.std() ** 3
    kurt = ((x - x.mean()) ** 4).mean() / x.std() ** 4 - 3
    print(f"skew={skew:.2f}  excess kurt={kurt:.1f}")
    print(f"share of total loss in worst 1% of trades: {np.sort(x)[:len(x)//100].sum()/x[x<0].sum()*100:.1f}%")
    print()
    # MFE capture
    for label, path in FILES:
        d = pd.read_feather(path)
        print(f"{label:8s} n={len(d):5d} mean_mfe={d['mfe'].mean()*100:+.3f}%  mean_mae={d['mae'].mean()*100:+.3f}%  "
              f"capture={d['net'].mean()/d['mfe'].mean()*100:+.1f}%  net/mae={(d['net'].mean()/abs(d['mae'].mean())):.2f}")
    print()
    # pooled by side
    print(df.groupby("side")["net"].agg(["count", "mean"]).assign(mean_pct=lambda t: (t["mean"] * 100).round(3)).to_string())
    # yearly table
    tab = df.groupby("year")["net"].agg(["count", "mean", "median"])
    tab["mean_pct"] = (tab["mean"] * 100).round(3)
    tab["median_pct"] = (tab["median"] * 100).round(3)
    print(tab[["count", "mean_pct", "median_pct"]].to_string())


if __name__ == "__main__":
    main()
