"""How much does each gate contribute?  Score = number of gates passed."""
from __future__ import annotations

import pandas as pd

S = "/mnt/d/crypto-data/sigval"


def row(d: pd.DataFrame) -> str:
    v = d["net"].to_numpy(float)
    up, dn = v[v > 0].sum(), -v[v < 0].sum()
    return f"n={len(d):5d} ev={v.mean()*100:+6.3f}% pf={up/dn:5.2f} tot={v.sum()*100:+7.0f}"


def main() -> None:
    d = pd.read_feather(f"{S}/ds_okx.ft")
    tr = d[d.year == 2025]
    a = d.atr_pct >= tr.atr_pct.quantile(0.2)
    b = d.btc_rng24 >= tr.btc_rng24.quantile(0.2)
    c = d.cong60 <= tr.cong60.quantile(0.8)
    d["score"] = a.astype(int) + b.astype(int) + c.astype(int)
    for y in (2024, 2025, 2026, 0):
        g = d if y == 0 else d[d.year == y]
        print(f"--- {y or 'all'}")
        for s in (0, 1, 2, 3):
            print(f"  score {s}: {row(g[g.score == s])}")
    print("\nsingle gates 2025+2026:")
    g = d[d.year.isin([2025, 2026])]
    for name, m in (("atr", a), ("btc_rng", b), ("cong", c)):
        print(f"  only {name:8s} {row(g[m])}")
    print(f"  none pass     {row(g[~a & ~b & ~c])}")


if __name__ == "__main__":
    main()
