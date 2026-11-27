"""Screen every ex-ante feature for a stable, monotone relation to net return.

Ranks are computed once; the week-cluster bootstrap then only resamples index
sets, so 22 features x 3 years x 1000 draws stays fast.
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

S = "/mnt/d/crypto-data/sigval"
FEATS = [
    "atr_pct", "atr_rank", "rng_pos", "d_hi", "d_lo", "ret1h", "ret24h", "ret7d",
    "ret3d", "ret30d", "rng30", "dd30", "ma240_slope", "ma960_r",
    "vol_ratio", "qv24", "rsi_f", "rsi_m", "rsi_s", "cti", "fastk", "cci",
    "ma120_r", "ma240_r", "sma15_r", "bars", "hour", "dow",
    "br1", "br24", "mkt1", "mkt24",
    "btc_ret1h", "btc_ret24", "btc_ret7d", "btc_rng24",
    "btc_ma120_r", "btc_ma240_r", "btc_rsi_f", "btc_atr_pct",
    "rel1h", "rel24h", "cong15", "cong60", "cong240", "pair_sig24",
]


def screen(d: pd.DataFrame, feat: str, nboot: int = 1000) -> dict:
    d = d.dropna(subset=[feat])
    x = d[feat].to_numpy(float)
    y = d["net"].to_numpy(float)
    rx = pd.Series(x).rank().to_numpy()
    ry = pd.Series(y).rank().to_numpy()
    rx = (rx - rx.mean()) / rx.std()
    ry = (ry - ry.mean()) / ry.std()
    rho = float((rx * ry).mean())
    wcodes = pd.factorize(d["week"])[0]
    order = np.argsort(wcodes, kind="stable")
    cut = np.cumsum(np.bincount(wcodes))[:-1]
    groups = np.split(order, cut)
    rng = np.random.default_rng(11)
    n = len(d)
    bs = np.empty(nboot)
    for b in range(nboot):
        pick = rng.integers(0, len(groups), len(groups))
        ii = np.concatenate([groups[k] for k in pick])
        bs[b] = (rx[ii] * ry[ii]).mean()
    lo, hi = np.quantile(bs, [0.025, 0.975])
    # decile spread: top 10% vs bottom 10% of the feature
    q = pd.qcut(np.arange(n), 10, labels=False)  # placeholder
    o = np.argsort(x)
    k = max(50, n // 10)
    bot = y[o[:k]].mean()
    top = y[o[-k:]].mean()
    spread = (top - bot) * 100
    sb = np.empty(200)
    for b in range(200):
        pick = rng.integers(0, len(groups), len(groups))
        ii = np.concatenate([groups[k2] for k2 in pick])
        order_b = ii[np.argsort(x[ii])]
        kk = max(50, len(ii) // 10)
        sb[b] = (y[order_b[-kk:]].mean() - y[order_b[:kk]].mean()) * 100
    return {"rho": rho, "lo": lo, "hi": hi, "spread": spread,
            "s_lo": np.quantile(sb, 0.025), "s_hi": np.quantile(sb, 0.975), "n": n}


def main() -> None:
    fr = []
    for y in (2024, 2025, 2026):
        d = pd.read_feather(f"{S}/ds_okx.ft")
        fr.append(d[d.year == y].assign(yr=y))
    df = pd.concat(fr, ignore_index=True)
    print(f"pooled n={len(df)}", flush=True)
    print(f"{'feature':>12} {'rho':>7} {'CI':>17} {'spread%':>8} {'CI':>17} "
          f"{'2024':>7} {'2025':>7} {'2026':>7} sign", flush=True)
    rows = []
    for f in FEATS:
        r = screen(df, f)
        per = {}
        for y in (2024, 2025, 2026):
            dy = df[df.year == y].dropna(subset=[f])
            rx = pd.Series(dy[f].to_numpy(float)).rank()
            ry = pd.Series(dy["net"].to_numpy(float)).rank()
            per[y] = float(np.corrcoef(rx, ry)[0, 1])
        signs = {np.sign(v) for v in per.values()}
        cons = "yes" if len(signs) == 1 else "no"
        print(f"{f:>12} {r['rho']:>+7.3f} [{r['lo']:>+6.3f},{r['hi']:>+6.3f}] "
              f"{r['spread']:>+8.2f} [{r['s_lo']:>+6.2f},{r['s_hi']:>+6.2f}] "
              f"{per[2024]:>+7.3f} {per[2025]:>+7.3f} {per[2026]:>+7.3f} {cons}", flush=True)
        rows.append({"feature": f, **r, "y2024": per[2024], "y2025": per[2025],
                     "y2026": per[2026], "consistent": cons})
    pd.DataFrame(rows).to_json(f"{S}/screen.json", orient="records", indent=1)
    print("ALLDONE")


if __name__ == "__main__":
    main()