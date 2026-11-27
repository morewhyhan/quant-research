"""Final summary tables for the entry-filter study."""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

S = "/mnt/d/crypto-data/sigval"


def row(d: pd.DataFrame) -> dict:
    v = d["net"].to_numpy(float)
    up, dn = v[v > 0].sum(), -v[v < 0].sum()
    return dict(n=int(len(d)), ev=round(float(v.mean()) * 100, 3), pf=round(float(up / dn), 3),
                total=round(float(v.sum()) * 100, 1), win=round(float((v > 0).mean()) * 100, 1),
                worst=round(float(np.percentile(v, 1)) * 100, 2))


def main() -> None:
    d = pd.read_feather(f"{S}/ds_okx.ft")
    tr = d[d.year == 2025]
    gate = (d.atr_pct >= tr.atr_pct.quantile(0.2)) & (d.btc_rng24 >= tr.btc_rng24.quantile(0.2)) & (d.cong60 <= tr.cong60.quantile(0.8))
    d["gate"] = gate
    out = {}
    for y in (2024, 2025, 2026):
        g = d[d.year == y]
        out[str(y)] = dict(base=row(g), keep=row(g[g.gate]), drop=row(g[~g.gate]))
    both = d[d.year.isin([2025, 2026])]
    out["2025+2026"] = dict(base=row(both), keep=row(both[both.gate]), drop=row(both[~both.gate]))
    for k, v in out.items():
        print(k, {kk: vv for kk, vv in v.items()})

    print("\nmonthly (2025-2026) base vs kept, pp per month")
    m = both.assign(month=both.entry_time.dt.strftime("%Y-%m"))
    t = m.groupby("month").apply(lambda g: pd.Series({"base": g.net.sum() * 100, "keep": g[g.gate].net.sum() * 100, "n": len(g)}), include_groups=False)
    print(t.round(2).to_string())
    print("negative months base", int((t.base < 0).sum()), "kept", int((t.keep < 0).sum()), "of", len(t))

    print("\nby tag")
    for tag, g in d.groupby(d["tag"].fillna("").astype(str).str.strip()):
        if len(g) < 50:
            continue
        print(f"  {tag:10s} base {row(g)} keep {row(g[g.gate])}")


if __name__ == "__main__":
    main()
