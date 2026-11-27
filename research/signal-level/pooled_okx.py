"""Pooled OKX-only statistics: edge test across 2024-2026."""
from __future__ import annotations

import json
import sys

import numpy as np
import pandas as pd

S = "/mnt/d/crypto-data/sigval"
SUFFIX = sys.argv[1] if len(sys.argv) > 1 else ""
if SUFFIX:
    FILES = {str(y): f"{S}/sig_okx_{y}{SUFFIX}.ft" for y in (2024, 2025, 2026)}
    CTRL = {str(y): f"{S}/ctrl_okx_{y}{SUFFIX}.ft" for y in (2024, 2025, 2026)}
else:
    FILES = {
        "2024": f"{S}/sig_okx_2024_ind.ft",
        "2025": f"{S}/sig_okx_2025_ind_v3.ft",
        "2026": f"{S}/sig_okx_2026_ind.ft",
    }
    CTRL = {
        "2024": f"{S}/ctrl_okx_2024.ft",
        "2025": f"{S}/ctrl_okx_2025_v3.ft",
        "2026": f"{S}/ctrl_okx_2026.ft",
    }


def load(path: str) -> pd.DataFrame:
    df = pd.read_feather(path)
    df["entry_time"] = pd.to_datetime(df["entry_time"], utc=True)
    df["week"] = df["entry_time"].dt.strftime("%G-W%V")
    return df


def boot_mean(x: np.ndarray, groups: np.ndarray, n_boot: int = 4000, seed: int = 7):
    rng = np.random.default_rng(seed)
    uniq, inv = np.unique(groups, return_inverse=True)
    buckets = [np.flatnonzero(inv == i) for i in range(len(uniq))]
    means = np.empty(n_boot)
    for b in range(n_boot):
        pick = rng.integers(0, len(uniq), len(uniq))
        vals = np.concatenate([x[buckets[i]] for i in pick])
        means[b] = vals.mean()
    return np.percentile(means, [2.5, 50, 97.5])


def describe(x: np.ndarray, groups: np.ndarray) -> dict:
    se = x.std(ddof=1) / np.sqrt(len(x))
    wins, losses = x[x > 0], x[x < 0]
    lo, mid, hi = boot_mean(x, groups)
    return {
        "n": len(x),
        "mean_pct": round(x.mean() * 100, 4),
        "median_pct": round(float(np.median(x)) * 100, 4),
        "sd_pct": round(x.std(ddof=1) * 100, 3),
        "t": round(x.mean() / se, 2),
        "ci": [round(lo * 100, 3), round(hi * 100, 3)],
        "win": round(float((x > 0).mean()) * 100, 2),
        "pf": round(wins.sum() / abs(losses.sum()), 3) if losses.sum() else None,
        "gross_pct": round((x.mean() + 0.001) * 100, 4),
        "mfe_pct": None,
        "mae_pct": None,
    }


def main() -> None:
    sig_all, ctrl_all = [], []
    out = {"years": {}, "pools": {}}
    for year, path in FILES.items():
        df = load(path)
        sig_all.append(df)
        blk = describe(df["net"].to_numpy(), df["week"].to_numpy())
        blk["mfe_pct"] = round(df["mfe"].mean() * 100, 3)
        blk["mae_pct"] = round(df["mae"].mean() * 100, 3)
        blk["months"] = int(df["entry_time"].dt.to_period("M").nunique())
        blk["months_pos"] = int((df.groupby(df["entry_time"].dt.to_period("M"))["net"].mean() > 0).sum())
        out["years"][year] = blk
    for year, path in CTRL.items():
        df = load(path)
        ctrl_all.append(df)
        out["pools"][f"ctrl_{year}"] = describe(df["net"].to_numpy(), df["week"].to_numpy())

    sig = pd.concat(sig_all, ignore_index=True)
    ctrl = pd.concat(ctrl_all, ignore_index=True)

    out["pools"]["signal_all"] = describe(sig["net"].to_numpy(), sig["week"].to_numpy())
    out["pools"]["signal_all"]["mfe_pct"] = round(sig["mfe"].mean() * 100, 3)
    out["pools"]["signal_all"]["mae_pct"] = round(sig["mae"].mean() * 100, 3)
    out["pools"]["ctrl_all"] = describe(ctrl["net"].to_numpy(), ctrl["week"].to_numpy())

    for side in ("long", "short"):
        s = sig[sig["side"] == side]
        out["pools"][f"signal_{side}"] = describe(s["net"].to_numpy(), s["week"].to_numpy())
        c = ctrl[ctrl["side"] == side]
        out["pools"][f"ctrl_{side}"] = describe(c["net"].to_numpy(), c["week"].to_numpy())

    # per-year diff of means with independent cluster bootstrap
    rng = np.random.default_rng(13)
    for year in FILES:
        s = load(FILES[year])
        c = load(CTRL[year])
        diffs = np.empty(3000)
        for b in range(3000):
            sv = s.sample(len(s), replace=True, random_state=int(rng.integers(1e9)))["net"].mean()
            cv = c.sample(len(c), replace=True, random_state=int(rng.integers(1e9)))["net"].mean()
            diffs[b] = sv - cv
        lo, mid, hi = np.percentile(diffs, [2.5, 50, 97.5]) * 100
        obs = (s["net"].mean() - c["net"].mean()) * 100
        out["years"][year]["diff_vs_ctrl_pct"] = round(obs, 4)
        out["years"][year]["diff_ci"] = [round(lo, 3), round(hi, 3)]
        out["years"][year]["p_diff_le_0"] = round(float((diffs <= 0).mean()), 3)

    # monthly breadth across the whole pool
    monthly = sig.groupby(sig["entry_time"].dt.to_period("M"))["net"].mean()
    out["pools"]["monthly_pos"] = int((monthly > 0).sum())
    out["pools"]["monthly_n"] = int(len(monthly))
    out["pools"]["month_means_pct"] = {str(k): round(v * 100, 3) for k, v in monthly.items()}

    json.dump(out, open(f"{S}/pooled_okx_only{SUFFIX}.json", "w"), indent=1)

    for k, v in out["pools"].items():
        if k == "month_means_pct":
            continue
        print(k, v)
    print()
    for k, v in out["years"].items():
        print(k, v)


if __name__ == "__main__":
    main()
