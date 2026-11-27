"""Univariate slicing of the signal pool: which signals lose, which win.

Every feature is ex-ante (known at the signal bar close).  Buckets are quantiles
computed on the pooled sample, so the same bucket edges apply to all years.
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

S = "/mnt/d/crypto-data/sigval"
FEATS = [
    "atr_pct", "atr_rank", "rng_pos", "d_hi", "d_lo", "ret1h", "ret24h", "ret7d",
    "vol_ratio", "qv24", "rsi_f", "rsi_m", "rsi_s", "cti", "fastk", "cci",
    "ma120_r", "ma240_r", "sma15_r", "bars",
]


def load() -> pd.DataFrame:
    frames = []
    for y in (2024, 2025, 2026):
        d = pd.read_feather(f"{S}/feat_okx_{y}.ft")
        d["year"] = y
        d["entry_time"] = pd.to_datetime(d["entry_time"], utc=True)
        d["week"] = d["entry_time"].dt.strftime("%G-W%V")
        frames.append(d)
    df = pd.concat(frames, ignore_index=True)
    df["net"] = df["net"].astype(float)
    return df


def cluster_se(x: np.ndarray, g: np.ndarray) -> float:
    """Cluster-robust SE of the mean (clusters = ISO weeks)."""
    if len(x) < 3:
        return np.nan
    df = pd.DataFrame({"x": x, "g": g})
    m = x.mean()
    s = df.groupby("g")["x"].agg(["sum", "count"])
    var = (((s["sum"] - s["count"] * m) ** 2).sum()) / (len(x) ** 2)
    return float(np.sqrt(var))


def row(x: np.ndarray, g: np.ndarray) -> str:
    w, l = x[x > 0], x[x < 0]
    pf = w.sum() / abs(l.sum()) if l.sum() else np.nan
    se = cluster_se(x, g)
    t = x.mean() / se if se and se > 0 else np.nan
    return (f"{len(x):>6} {x.mean()*100:>+7.3f} {np.median(x)*100:>+7.3f} "
            f"{(x>0).mean()*100:>6.1f} {pf:>6.3f} {t:>+6.2f} {x.sum()*100:>+8.0f}")


def slice_feature(df: pd.DataFrame, col: str, q: int = 5) -> None:
    d = df.dropna(subset=[col])
    if d[col].nunique() < q:
        return
    try:
        d = d.assign(b=pd.qcut(d[col], q, duplicates="drop"))
    except ValueError:
        return
    print(f"\n### {col}   (n={len(d)})")
    print(f"{'bucket':>22} {'n':>6} {'mean%':>7} {'med%':>7} {'win%':>6} {'PF':>6} {'t':>6} {'sum%':>8}")
    for b, g in d.groupby("b", observed=True):
        x = g["net"].to_numpy()
        print(f"{str(b):>22} " + row(x, g["week"].to_numpy()))
        # same-sign check across years
        per = []
        for y in (2024, 2025, 2026):
            gy = g[g["year"] == y]
            per.append(f"{gy['net'].mean()*100:+6.2f}" if len(gy) > 30 else "     -")
        print(f"{'':>22} {'2024/25/26:':>11} " + " ".join(per))


def main() -> None:
    df = load()
    print(f"pooled {len(df)} signals  2024={int((df.year==2024).sum())} "
          f"2025={int((df.year==2025).sum())} 2026={int((df.year==2026).sum())}")
    print(f"overall mean {df['net'].mean()*100:+.3f}%  PF "
          f"{df.loc[df.net>0,'net'].sum()/abs(df.loc[df.net<0,'net'].sum()):.3f}")
    cols = sys.argv[1:] or FEATS + ["tag", "side", "hour", "dow"]
    for c in cols:
        if c in ("tag", "side"):
            print(f"\n### {c}")
            print(f"{'value':>22} {'n':>6} {'mean%':>7} {'med%':>7} {'win%':>6} {'PF':>6} {'t':>6} {'sum%':>8}")
            for v, g in df.groupby(c):
                print(f"{str(v):>22} " + row(g["net"].to_numpy(), g["week"].to_numpy()))
            continue
        slice_feature(df, c)


if __name__ == "__main__":
    main()
