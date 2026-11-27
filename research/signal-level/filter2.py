"""Composite entry filters: thresholds fixed on 2025, evaluated on 2026 / 2024."""
from __future__ import annotations

import numpy as np
import pandas as pd

S = "/mnt/d/crypto-data/sigval"


def boot(d: pd.DataFrame, nboot: int = 2000, seed: int = 7) -> tuple[float, float, float]:
    x = d["net"].to_numpy(float)
    w = pd.factorize(d["week"])[0]
    idx = np.split(np.argsort(w, kind="stable"), np.cumsum(np.bincount(w))[:-1])
    rng = np.random.default_rng(seed)
    m = np.empty(nboot)
    for b in range(nboot):
        rows = np.concatenate([idx[i] for i in rng.integers(0, len(idx), len(idx))])
        m[b] = x[rows].mean()
    return x.mean(), np.percentile(m, 2.5), np.percentile(m, 97.5)


def line(tag: str, d: pd.DataFrame) -> str:
    v = d["net"].to_numpy(float)
    up, dn = v[v > 0].sum(), -v[v < 0].sum()
    return f"{tag:22s} {len(d):6d} {v.mean()*100:+7.3f}% {up/dn:5.2f} {v.sum()*100:+8.1f}"


def main() -> None:
    d = pd.read_feather(f"{S}/ds_okx.ft")
    d["week"] = d["entry_time"].dt.strftime("%G-%V")
    tr = d[d["year"] == 2025]
    q = {c: (tr[c].quantile(0.2), tr[c].quantile(0.8)) for c in
         ("cong15", "cong60", "cong240", "btc_rng24", "ma240_slope", "mkt1", "mkt24", "atr_pct", "br1", "br24")}
    print({k: (round(a, 4), round(b, 4)) for k, (a, b) in q.items()})
    masks = {
        "base": pd.Series(True, index=d.index),
        "A cong60": d["cong60"] <= q["cong60"][1],
        "B A+btc_rng24": (d["cong60"] <= q["cong60"][1]) & (d["btc_rng24"] >= q["btc_rng24"][0]),
        "C B+ma240_slope": (d["cong60"] <= q["cong60"][1]) & (d["btc_rng24"] >= q["btc_rng24"][0]) & (d["ma240_slope"] >= q["ma240_slope"][0]),
        "D B+mkt1+mkt24": (d["cong60"] <= q["cong60"][1]) & (d["btc_rng24"] >= q["btc_rng24"][0]) & (d["mkt1"] <= q["mkt1"][1]) & (d["mkt24"] >= q["mkt24"][0]),
        "E B+atr hi": (d["cong60"] <= q["cong60"][1]) & (d["btc_rng24"] >= q["btc_rng24"][0]) & (d["atr_pct"] >= q["atr_pct"][0]),
        "F all of C+D": (d["cong60"] <= q["cong60"][1]) & (d["btc_rng24"] >= q["btc_rng24"][0]) & (d["ma240_slope"] >= q["ma240_slope"][0]) & (d["mkt1"] <= q["mkt1"][1]) & (d["mkt24"] >= q["mkt24"][0]),
    }
    for name, m in masks.items():
        print(f"--- {name}")
        for y in (2025, 2026, 2024):
            sub = d[(d["year"] == y) & m]
            print(line(f"  {y}", sub))
        k = d[(d["year"] == 2026) & m]
        m16, a, b = boot(k)
        m26, a2, b2 = boot(d[(d["year"] == 2026)])
        print(f"  2026 ci kept [{a*100:+.3f},{b*100:+.3f}]  base [{a2*100:+.3f},{b2*100:+.3f}]")
        both = d[d["year"].isin([2025, 2026]) & m]
        mb, ab, bb = boot(both)
        print(f"  2025+26 kept {mb*100:+.3f}% CI [{ab*100:+.3f},{bb*100:+.3f}]  n={len(both)} retain {m[d.year.isin([2025,2026])].mean():.0%}")


if __name__ == "__main__":
    main()
