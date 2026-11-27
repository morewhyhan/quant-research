"""Test whether dropping the worst group of any ex-ante feature improves EV.

Every threshold is learned on 2025 only (the worst-side quintile by 2025 mean),
then applied unchanged to 2026 (holdout) and 2024 (stress).  Week-clustered
bootstrap gives a CI for the 2026 mean and for the gain over the baseline.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

S = "/mnt/d/crypto-data/sigval"
FEATS = [
    "atr_pct", "rng_pos", "ret7d", "ret24h", "ret30d", "rng30", "dd30",
    "vol_ratio", "qv24", "fastk", "bars", "br1", "mkt1", "mkt24", "br24",
    "rel1h", "cong15", "cong60", "cong240", "btc_rng24", "ma240_slope",
]


def boot(d: pd.DataFrame, nboot: int = 2000, seed: int = 5) -> tuple[float, float, float]:
    x = d["net"].to_numpy(float)
    w = pd.factorize(d["week"])[0]
    idx = np.split(np.argsort(w, kind="stable"), np.cumsum(np.bincount(w))[:-1])
    rng = np.random.default_rng(seed)
    m = np.empty(nboot)
    for b in range(nboot):
        pick = rng.integers(0, len(idx), len(idx))
        rows = np.concatenate([idx[i] for i in pick])
        m[b] = x[rows].mean()
    return x.mean(), np.percentile(m, 2.5), np.percentile(m, 97.5)


def stats(d: pd.DataFrame) -> str:
    n = len(d)
    v = d["net"].to_numpy(float)
    up = v[v > 0].sum()
    dn = -v[v < 0].sum()
    pf = up / dn if dn > 0 else np.inf
    return f"{n:6d}  {v.mean()*100:+7.3f}%  {pf:5.2f}  {v.sum()*100:+8.1f}"


def main() -> None:
    d = pd.read_feather(f"{S}/ds_okx.ft")
    d["week"] = d["entry_time"].dt.strftime("%G-%V")
    tr = d[d["year"] == 2025]
    print(f"baseline: 2024 {stats(d[d.year==2024])} | 2025 {stats(tr)} | 2026 {stats(d[d.year==2026])}")
    print()
    print("rule (worst 2025 quintile dropped)      year   n     mean%     pf     total%")
    rows = []
    for f in FEATS:
        if f not in d.columns:
            continue
        q20, q80 = tr[f].quantile([0.2, 0.8])
        lo = tr[tr[f] <= q20]["net"].mean()
        hi = tr[tr[f] >= q80]["net"].mean()
        weak = "lo" if lo < hi else "hi"  # drop the side with the worse 2025 mean
        keep = d[f] <= q20 if weak == "hi" else d[f] >= q80
        for y in (2025, 2026, 2024):
            sub = d[(d["year"] == y)]
            kept = sub[keep.loc[sub.index]]
            base = sub["net"].mean()
            rows.append((f, weak, y, kept, base))
    # group by feature for compact output
    for f in FEATS:
        if f not in d.columns:
            continue
        sel = [r for r in rows if r[0] == f]
        for (_, weak, y, kept, base) in sel:
            tag = "    " if y == 2025 else "    "
            print(f"{f:12s} drop {'low ' if weak=='lo' else 'high'}  {y} {tag}{stats(kept)}  (base {base*100:+.3f}%)")
        k26 = [r for r in sel if r[2] == 2026][0][3]
        m, a, b = boot(k26)
        g = m - d[d.year == 2026]["net"].mean()
        print(f"{'':12s}  2026 kept mean {m*100:+.3f}% CI [{a*100:+.3f},{b*100:+.3f}]  vs base {g*100:+.3f}pp   retain {len(k26)/len(d[d.year==2026]):.0%}")
        print()


if __name__ == "__main__":
    main()
