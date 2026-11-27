"""Robustness of filter E: cong60 <= q80, btc_rng24 >= q20, atr_pct >= q20."""
from __future__ import annotations

import numpy as np
import pandas as pd

S = "/mnt/d/crypto-data/sigval"


def boot(d: pd.DataFrame, nboot: int = 2000, seed: int = 3) -> tuple[float, float, float]:
    x = d["net"].to_numpy(float)
    w = pd.factorize(d["week"])[0]
    idx = np.split(np.argsort(w, kind="stable"), np.cumsum(np.bincount(w))[:-1])
    rng = np.random.default_rng(seed)
    m = np.empty(nboot)
    for b in range(nboot):
        rows = np.concatenate([idx[i] for i in rng.integers(0, len(idx), len(idx))])
        m[b] = x[rows].mean()
    return x.mean(), np.percentile(m, 2.5), np.percentile(m, 97.5)


def ev(d: pd.DataFrame) -> str:
    v = d["net"].to_numpy(float)
    up, dn = v[v > 0].sum(), -v[v < 0].sum()
    return f"{len(d):5d} {v.mean()*100:+7.3f}% {up/dn:5.2f}"


def main() -> None:
    d = pd.read_feather(f"{S}/ds_okx.ft")
    d["week"] = d["entry_time"].dt.strftime("%G-%V")
    tr = d[d["year"] == 2025]
    th = {"cong60": tr["cong60"].quantile(0.8), "btc_rng24": tr["btc_rng24"].quantile(0.2), "atr_pct": tr["atr_pct"].quantile(0.2)}
    keep = (d["cong60"] <= th["cong60"]) & (d["btc_rng24"] >= th["btc_rng24"]) & (d["atr_pct"] >= th["atr_pct"])
    d["keep"] = keep
    print("thresholds", {k: round(v, 4) for k, v in th.items()})

    print("\n== quarters (base -> E)")
    d["q"] = d["entry_time"].dt.to_period("Q").astype(str)
    for q, g in d.groupby("q"):
        print(f"  {q}  base {ev(g)}   E {ev(g[g.keep])}")

    print("\n== halves of each year")
    for y in (2024, 2025, 2026):
        g = d[d.year == y]
        mid = g["entry_time"].quantile(0.5)
        for tag, gg in (("H1", g[g.entry_time < mid]), ("H2", g[g.entry_time >= mid])):
            print(f"  {y}{tag}  base {ev(gg)}   E {ev(gg[gg.keep])}")

    print("\n== bootstrap CI of E vs base")
    for y in (2024, 2025, 2026):
        g = d[d.year == y]
        m1, a1, b1 = boot(g[g.keep])
        m0, a0, b0 = boot(g)
        print(f"  {y}: E {m1*100:+.3f}% [{a1*100:+.3f},{b1*100:+.3f}]  base {m0*100:+.3f}% [{a0*100:+.3f},{b0*100:+.3f}]  gain {(m1-m0)*100:+.3f}pp")

    print("\n== pair-level (>=30 signals in 2025-2026)")
    g = d[d.year.isin([2025, 2026])]
    rows = []
    for p, gg in g.groupby("pair"):
        if len(gg) < 30 or gg.keep.sum() < 10:
            continue
        rows.append((p, len(gg), gg.net.mean() * 100, gg[gg.keep].net.mean() * 100))
    r = pd.DataFrame(rows, columns=["pair", "n", "base", "keep"])
    r["gain"] = r["keep"] - r["base"]
    print(f"  pairs {len(r)}, E better in {(r.gain>0).mean():.0%}")
    print(f"  base mean of means {r.base.mean():+.3f}% -> {r.keep.mean():+.3f}%")

    print("\n== threshold grid (train 2025 EV / 2026 EV / 2024 EV)")
    for aq in (0.1, 0.2, 0.3):
        for bq in (0.1, 0.2, 0.3):
            for cq in (0.7, 0.8, 0.9):
                th = {"cong60": tr["cong60"].quantile(cq), "btc_rng24": tr["btc_rng24"].quantile(bq), "atr_pct": tr["atr_pct"].quantile(aq)}
                k = (d.cong60 <= th["cong60"]) & (d.btc_rng24 >= th["btc_rng24"]) & (d.atr_pct >= th["atr_pct"])
                vals = []
                for y in (2025, 2026, 2024):
                    gg = d[(d.year == y) & k]
                    vals.append(gg.net.mean() * 100)
                print(f"  atr q{aq:.0%} rng q{bq:.0%} cong q{cq:.0%}: {vals[0]:+.3f} {vals[1]:+.3f} {vals[2]:+.3f}  retain {k.mean():.0%}")


if __name__ == "__main__":
    main()
