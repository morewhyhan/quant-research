"""Which parts of filter E survive without cross-pair state?

Everything here must be computable per-pair from the pair dataframe plus BTC
informative data, so that it can run live exactly as it runs in backtest.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

S = "/mnt/d/crypto-data/sigval"


def ev(d: pd.DataFrame) -> str:
    v = d["net"].to_numpy(float)
    up, dn = v[v > 0].sum(), -v[v < 0].sum()
    return f"n={len(d):5d} {v.mean()*100:+7.3f}% pf {up/dn:5.2f}"


def main() -> None:
    d = pd.read_feather(f"{S}/ds_okx.ft")
    tr = d[d.year == 2025]
    q = lambda c, x: tr[c].quantile(x)
    combos = {
        "atr only": d.atr_pct >= q("atr_pct", .2),
        "btc_rng24 only": d.btc_rng24 >= q("btc_rng24", .2),
        "atr+btc_rng": (d.atr_pct >= q("atr_pct", .2)) & (d.btc_rng24 >= q("btc_rng24", .2)),
        "atr+btc_rng+cong": (d.atr_pct >= q("atr_pct", .2)) & (d.btc_rng24 >= q("btc_rng24", .2)) & (d.cong60 <= q("cong60", .8)),
        "atr+btc_rng+btc1h>-0.5%": (d.atr_pct >= q("atr_pct", .2)) & (d.btc_rng24 >= q("btc_rng24", .2)) & (d.btc_ret1h > -0.005),
        "atr+btc_rng+mkt1<2.5%": (d.atr_pct >= q("atr_pct", .2)) & (d.btc_rng24 >= q("btc_rng24", .2)) & (d.mkt1 < 0.025),
    }
    for name, m in combos.items():
        out = []
        for y in (2024, 2025, 2026):
            out.append(f"{y}: {ev(d[(d.year == y) & m])}")
        print(f"{name:26s} retain {m.mean():.0%} | " + " | ".join(out))

    print("\ncorr cong60 vs market features")
    sub = d[["cong60", "mkt1", "br1", "btc_ret1h", "btc_rng24"]].corr(method="spearman")["cong60"]
    print(sub.round(3).to_string())

    print("\ncong effect inside the atr+btc_rng filter (2025+2026)")
    base = (d.atr_pct >= q("atr_pct", .2)) & (d.btc_rng24 >= q("btc_rng24", .2))
    g = d[base & d.year.isin([2025, 2026])]
    for lo, hi in ((0, 5), (5, 30), (30, 92), (92, 10**6)):
        gg = g[(g.cong60 >= lo) & (g.cong60 < hi)]
        print(f"  cong60 [{lo},{hi}): {ev(gg)}")


if __name__ == "__main__":
    main()
