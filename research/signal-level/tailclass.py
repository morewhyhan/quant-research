"""Predict the losing tail instead of the average return.

Target: net <= -2% (about one trade in six).  A classifier is a much better fit
than a regressor because the label is concentrated, and the decision we can act
on is "keep / drop", not "how much will it make".
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score

S = "/mnt/d/crypto-data/sigval"
DROP = {"pair", "side", "tag", "entry_time", "exit_time", "reason", "net", "gross",
        "minutes", "mae", "mfe", "entry_price", "exit_price", "hour_ts", "bars_raw"}
THR = -0.02


def load():
    ds = pd.read_feather(f"{S}/ds_okx.ft")
    ds["year"] = pd.to_datetime(ds["entry_time"]).dt.year
    feat = [c for c in ds.columns
            if c not in DROP and c != "year" and pd.api.types.is_numeric_dtype(ds[c])]
    keep = [c for c in feat if ds[c].notna().mean() > 0.5]
    print(f"rows {len(ds)}  features {len(keep)}")
    print("features:", ", ".join(keep))
    X = ds[keep].astype("float64")
    X = X.fillna(X.median())
    X = X.replace([np.inf, -np.inf], 0.0)
    # rank within year, so year-level shifts cannot act as an identity shortcut
    X = X.groupby(ds["year"].to_numpy()).rank(pct=True)
    y = (ds["net"] <= THR).astype(int)
    return ds, X, y, keep


def fit_eval(X, y, mask_tr, mask_te, label, keep_rates=(0.5, 0.6, 0.7, 0.8, 0.9, 0.95)):
    m = HistGradientBoostingClassifier(max_depth=3, max_iter=300, learning_rate=0.05,
                                       min_samples_leaf=60, l2_regularization=1.0,
                                       class_weight="balanced", random_state=7)
    m.fit(X[mask_tr], y[mask_tr])
    p = m.predict_proba(X[mask_te])[:, 1]
    base_rate = y[mask_te].mean()
    print(f"\n=== {label}: train {mask_tr.sum()} test {mask_te.sum()}  "
          f"tail rate {base_rate:.3f}  AUC {roc_auc_score(y[mask_te], p):.3f}")
    ev = X.index  # placeholder to keep linters quiet
    net = None  # filled by caller
    return m, p, base_rate


def deciles(p, net, label):
    q = pd.qcut(pd.Series(p).rank(method="first"), 10, labels=False)
    df = pd.DataFrame({"q": q, "net": net})
    g = df.groupby("q")["net"].agg(["count", "mean", "median"])
    g["mean"] = g["mean"] * 100
    g["median"] = g["median"] * 100
    g["tail_rate"] = df.groupby("q")["net"].apply(lambda s: (s <= THR).mean())
    print(f"\n[{label}] decile (0 = predicted safest) -> realised net")
    print(g.round(3).to_string())


def keep_table(p, net, label):
    print(f"\n[{label}] keep the safest k% -> realised per-trade net")
    print(f"{'keep%':>6} {'n':>6} {'ev%':>8} {'tail%':>7} {'worst5%':>8}")
    order = np.argsort(-p)  # safest first
    for k in (50, 60, 70, 80, 90, 95, 100):
        idx = order[: int(len(order) * k / 100)]
        v = net[idx]
        print(f"{k:>6} {len(idx):>6} {v.mean() * 100:>8.3f} {float((v <= THR).mean()) * 100:>7.1f} "
              f"{np.percentile(v, 5) * 100:>8.2f}")


def main():
    ds, X, y, keep = load()
    net = ds["net"].to_numpy()
    yr = ds["year"].to_numpy()
    print("\nbase rate by year:",
          {int(k): round(float(v), 3) for k, v in pd.Series(y).groupby(yr).mean().items()})

    for tr_years, te_years, label in (
        (("2025",), ("2026",), "train 2025 -> test 2026"),
        (("2024",), ("2025", "2026"), "train 2024 -> test 2025+2026"),
        (("2025", "2026"), ("2024",), "train 2025+2026 -> test 2024"),
        (("2024", "2025"), ("2026",), "train 2024+2025 -> test 2026"),
    ):
        m_tr = np.isin(yr, [int(t) for t in tr_years])
        m_te = np.isin(yr, [int(t) for t in te_years])
        m, p, base = fit_eval(X, y, m_tr, m_te, label)
        deciles(p, net[m_te], label + " deciles")
        keep_table(p, net[m_te], label + " keep")

    # single-feature reference
    if "atr_pct" in X.columns:
        p = X["atr_pct"].to_numpy()
        m_te = yr == 2026
        print(f"\n[single feature atr_pct] AUC on 2026: "
              f"{roc_auc_score(y[m_te], p[m_te]):.3f} (sign flipped is fine)")
        keep_table(-p[m_te], net[m_te], "atr_pct 2026")


if __name__ == "__main__":
    main()
