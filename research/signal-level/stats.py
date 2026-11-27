"""Statistical summary of a signal-level run: is the per-trade edge real?"""
from __future__ import annotations

import argparse
import json

import numpy as np
import pandas as pd


def boot_ci(x: np.ndarray, groups: np.ndarray, n_boot: int = 5000, seed: int = 7):
    """Cluster bootstrap: resample groups (e.g. ISO weeks) with replacement."""
    rng = np.random.default_rng(seed)
    uniq = np.unique(groups)
    idx = {g: np.flatnonzero(groups == g) for g in uniq}
    means = np.empty(n_boot)
    for b in range(n_boot):
        pick = rng.choice(uniq, size=len(uniq), replace=True)
        vals = np.concatenate([x[idx[g]] for g in pick])
        means[b] = vals.mean()
    return np.percentile(means, [2.5, 50, 97.5])


def summarize(df: pd.DataFrame, label: str) -> dict:
    x = df["net"].to_numpy()
    n = len(x)
    sd = x.std(ddof=1)
    se = sd / np.sqrt(n)
    t = x.mean() / se if se else np.nan
    wins = x[x > 0]
    losses = x[x < 0]
    pf = wins.sum() / abs(losses.sum()) if len(losses) and losses.sum() else np.nan
    weeks = df["entry_time"].dt.strftime("%G-W%V").to_numpy()
    lo, mid, hi = boot_ci(x, weeks, n_boot=2000)
    order = np.sort(x)
    return {
        "label": label,
        "n": n,
        "mean_pct": round(x.mean() * 100, 4),
        "median_pct": round(float(np.median(x)) * 100, 4),
        "sd_pct": round(sd * 100, 3),
        "t_stat": round(float(t), 2),
        "week_boot_lo_pct": round(lo * 100, 3),
        "week_boot_hi_pct": round(hi * 100, 3),
        "win_rate": round(float((x > 0).mean()) * 100, 2),
        "pf": round(float(pf), 3),
        "sum_pct": round(x.sum() * 100, 1),
        "worst5_sum_pct": round(order[:5].sum() * 100, 1),
        "best5_sum_pct": round(order[-5:].sum() * 100, 1),
        "pairs": int(df["pair"].nunique()),
        "pairs_pos": int((df.groupby("pair")["net"].mean() > 0).sum()),
        "months": int(df["entry_time"].dt.to_period("M").nunique()),
        "months_pos": int((df.groupby(df["entry_time"].dt.to_period("M"))["net"].mean() > 0).sum()),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--json", default="")
    args = ap.parse_args()

    out = {}
    frames = {}
    for p in args.paths:
        df = pd.read_feather(p)
        df["entry_time"] = pd.to_datetime(df["entry_time"], utc=True)
        df["exit_time"] = pd.to_datetime(df["exit_time"], utc=True)
        frames[p] = df

    rows = []
    for p, df in frames.items():
        label = p.split("/")[-1].replace(".ft", "")
        rows.append(summarize(df, label))
        for side, sub in df.groupby("side"):
            rows.append(summarize(sub, f"{label}:{side}"))
        for piece, sub in df.groupby(df["entry_time"].dt.to_period("Q")):
            rows.append(summarize(sub, f"{label}:{piece}"))
        out[label] = {
            "by_reason": df.groupby("reason")["net"].agg(["count", "mean", "sum"]).round(5).to_dict("index"),
            "by_month": df.groupby(df["entry_time"].dt.to_period("M"))["net"].agg(["count", "mean", "sum"]).round(5).astype(str).to_dict("index"),
            "by_pair_mean_top": df.groupby("pair")["net"].mean().sort_values().tail(5).round(4).to_dict(),
            "by_pair_mean_bottom": df.groupby("pair")["net"].mean().sort_values().head(5).round(4).to_dict(),
        }

    tab = pd.DataFrame(rows)
    pd.set_option("display.width", 220)
    print(tab.to_string(index=False))
    if args.json:
        def _keys(obj):
            if isinstance(obj, dict):
                return {str(k): _keys(v) for k, v in obj.items()}
            return obj

        with open(args.json, "w") as fh:
            json.dump(_keys(out), fh, indent=1, default=str)
        print("wrote", args.json)


if __name__ == "__main__":
    main()
