"""Can ex-ante features separate the losers from the winners?

Train on one year, test on another.  Everything is rank-transformed inside the
training year, so the model only ever sees monotone information and cannot
exploit scale drift between years.  We report how much of the net-return
variance the features explain and what the tradable decile spread looks like
out of sample.
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import r2_score

S = "/mnt/d/crypto-data/sigval"
NUM = [
    "atr_pct", "atr_rank", "rng_pos", "d_hi", "d_lo", "ret1h", "ret24h", "ret7d",
    "vol_ratio", "qv24", "rsi_f", "rsi_m", "rsi_s", "cti", "fastk", "cci",
    "ma120_r", "ma240_r", "sma15_r", "bars", "hour", "dow",
    "br1", "br24", "mkt1", "mkt24",
    "btc_ret1h", "btc_ret24", "btc_ret7d", "btc_rng24",
    "btc_ma120_r", "btc_ma240_r", "btc_rsi_f", "btc_atr_pct",
]


def prep(df: pd.DataFrame) -> pd.DataFrame:
    d = df.copy()
    for c in NUM:
        d[c] = d.groupby("year")[c].rank(pct=True)
    d = pd.concat([d, pd.get_dummies(d["tag"], prefix="tag").astype(float),
                   pd.get_dummies(d["side"], prefix="side").astype(float)], axis=1)
    d[NUM] = d[NUM].fillna(0.5)
    return d


def cols_of(d: pd.DataFrame) -> list[str]:
    return NUM + [c for c in d.columns if c.startswith(("tag_", "side_"))]


def evaluate(name: str, tr: pd.DataFrame, te: pd.DataFrame, ycol: str = "net") -> None:
    cl = cols_of(tr)
    m = HistGradientBoostingRegressor(max_depth=3, max_iter=200, learning_rate=0.05,
                                      min_samples_leaf=60, l2_regularization=1.0,
                                      random_state=7)
    m.fit(tr[cl], tr[ycol].clip(-0.01, 0.01))
    p = m.predict(te[cl])
    y = te["net"].to_numpy()
    print(f"\n=== {name}: train {len(tr)} -> test {len(te)}")
    print(f"R2(test) {r2_score(y, p):+.4f}   spearman "
          f"{pd.Series(p).corr(pd.Series(y), method='spearman'):+.3f}")
    q = pd.qcut(pd.Series(p).rank(method="first"), 10, labels=False)
    t = pd.DataFrame({"q": q, "net": y})
    g = t.groupby("q")["net"].agg(["count", "mean", "median"])
    g["mean%"] = g["mean"] * 100
    g["pf"] = t.groupby("q")["net"].apply(lambda x: x[x > 0].sum() / abs(x[x < 0].sum()))
    print(g[["count", "mean%", "pf"]].round(3).to_string())
    allm = y.mean() * 100
    for frac in (0.1, 0.3, 0.5):
        k = int(len(y) * frac)
        cut = np.sort(p)[-k]
        sel = y[p >= cut]
        print(f"  keep top {int(frac*100):>2}%: n={len(sel):>5} mean {sel.mean()*100:+.3f}% "
              f"(vs {allm:+.3f}% for all), PF "
              f"{sel[sel>0].sum()/abs(sel[sel<0].sum()):.3f}")
    # ridge for signed, interpretable coefficients
    r = Ridge(alpha=100.0).fit(tr[cl].fillna(0.5), tr[ycol].clip(-0.01, 0.01))
    co = pd.Series(r.coef_, index=cl).sort_values()
    print("  ridge: most negative " + ", ".join(f"{k}{v:+.4f}" for k, v in co.head(5).items()))
    print("  ridge: most positive " + ", ".join(f"{k}{v:+.4f}" for k, v in co.tail(5).items()))


def main() -> None:
    d = prep(pd.read_feather(f"{S}/ds_okx.ft"))
    y24, y25, y26 = (d[d.year == y] for y in (2024, 2025, 2026))
    evaluate("2025 -> 2026 (holdout)", y25, y26)
    evaluate("2025+2026 -> 2024 (stress)", pd.concat([y25, y26]), y24)
    evaluate("2024 -> 2025+2026", y24, pd.concat([y25, y26]))


if __name__ == "__main__":
    main()