"""Does the in-trade state (running MFE/MAE, current P&L) predict the rest?

A. descriptive: given the state at T minutes, what happens to the remainder?
B. decision: if we exit at T on a condition, what is the per-trade gross EV and
   how does the left tail move?  Rules are swept on 2025 and then applied
   unchanged to 2026 and 2024.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

S = "/mnt/d/crypto-data/sigval"
YEARS = ("2024", "2025", "2026")
CPS = (30, 60, 120, 240)


def load(year):
    return (pd.read_feather(f"{S}/path_okx_{year}_path.ft"),
            pd.read_feather(f"{S}/path_okx_{year}_sig.ft"))


def state_at(p, s, cp):
    sub = p[p["minutes"] <= cp]
    if sub.empty:
        return pd.DataFrame()
    st = sub.groupby("tid", sort=False).tail(1).copy()
    st = st.merge(s[["tid", "gross", "net", "reason", "minutes"]], on="tid",
                  suffixes=("", "_fin"))
    st = st[st["minutes_fin"] > cp]
    st["rest"] = st["gross"] - st["profit"]
    return st


def table(st, col, edges, label):
    print(f"\n[{label}] bucket -> what happens after T")
    print(f"{'bucket':>14} {'n':>6} {'pnl_at_T':>9} {'rest_mean':>10} {'rest_med':>9} "
          f"{'P(rest>0)':>9} {'final_mean':>11}")
    b = pd.cut(st[col], edges, right=False)
    for k, g in st.groupby(b, observed=True):
        print(f"{str(k):>14} {len(g):>6} {g['profit'].mean() * 100:>9.2f} "
              f"{g['rest'].mean() * 100:>10.2f} {g['rest'].median() * 100:>9.2f} "
              f"{float((g['rest'] > 0).mean()):>9.2f} {g['gross'].mean() * 100:>11.2f}")


def evaluate(st, mask, base_ev):
    if mask.sum() < 200:
        return None
    v = np.where(mask, st["profit"], st["gross"])
    return dict(n=int(mask.sum()), ev=v.mean() * 100, lift=v.mean() * 100 - base_ev,
                worst5=np.percentile(v, 5) * 100,
                cut_mean=st.loc[mask, "profit"].mean() * 100,
                held_mean=st.loc[mask, "gross"].mean() * 100)


def rules(st):
    out = {}
    for X in (0.01, 0.015, 0.02, 0.025, 0.03, 0.04):
        out[f"pnl>={X:.1%} -> exit"] = st["profit"] >= X
    for X in (0.01, 0.015, 0.02, 0.03):
        for frac in (0.5, 1 / 3, 0.15):
            out[f"pnl>={X:.1%}&pnl<={frac:.2f}*mfe"] = (
                (st["mfe"] >= X) & (st["profit"] <= frac * st["mfe"]))
    for A in (0.02, 0.03, 0.04, 0.05):
        out[f"mae>={A:.0%} -> exit"] = st["mae"] >= A
        out[f"mae>={A:.0%}&pnl<0"] = (st["mae"] >= A) & (st["profit"] < 0)
    for L in (-0.01, -0.02, -0.03):
        out[f"pnl<={L:.0%} -> exit"] = st["profit"] <= L
    out["exit at T (no rule)"] = pd.Series(True, index=st.index)
    return out


def main():
    print("=" * 100)
    print("A. 在 T 分钟已知的状态，之后剩下什么")
    for year in YEARS:
        p, s = load(year)
        for cp in (60, 240):
            st = state_at(p, s, cp)
            if st.empty:
                continue
            table(st, "profit", [-9, -0.03, -0.015, -0.005, 0.005, 0.015, 0.03, 9],
                  f"{year} T={cp}m current P&L")
            table(st, "mae", [0, 0.005, 0.01, 0.02, 0.03, 0.05, 9],
                  f"{year} T={cp}m running MAE")

    print("\n" + "=" * 100)
    print("B. 在 T 分钟按条件离场：逐笔 gross EV 与尾部")
    rows = []
    for year in YEARS:
        p, s = load(year)
        base_ev = s["gross"].mean() * 100
        print(f"\n--- {year}: 基准 EV {base_ev:+.3f}%  n={len(s)}  "
              f"最差5% {np.percentile(s['net'], 5) * 100:+.2f}%")
        for cp in CPS:
            st = state_at(p, s, cp)
            if st.empty:
                continue
            best = None
            for name, m in rules(st).items():
                r = evaluate(st, m, base_ev)
                if r is None:
                    continue
                r.update(year=year, cp=cp, rule=name)
                rows.append(r)
                if best is None or r["ev"] > best["ev"]:
                    best = r
            if best:
                print(f"  T={cp:>3}m 最优: {best['rule']:<30} n={best['n']:>5} "
                      f"EV {best['ev']:+.3f}% (lift {best['lift']:+.3f}) "
                      f"离场 {best['cut_mean']:+.2f}% / 原持有 {best['held_mean']:+.2f}% "
                      f"最差5% {best['worst5']:+.2f}%")

    df = pd.DataFrame(rows)
    df.to_csv(f"{S}/path_rules.csv", index=False)

    print("\n" + "=" * 100)
    print("C. 2025 上提升最大的规则，原样用到 2026 / 2024")
    tr = df[df["year"] == "2025"]
    top = tr.sort_values("lift", ascending=False).head(10)
    for _, r in top.iterrows():
        line = f"  T={r['cp']:>3.0f}m {r['rule']:<30}"
        for year in ("2025", "2026", "2024"):
            hit = df[(df["year"] == year) & (df["cp"] == r["cp"]) & (df["rule"] == r["rule"])]
            line += (f" | {year} n={int(hit['n'].iat[0]):>5} lift={hit['lift'].iat[0]:+.3f} "
                     f"ev={hit['ev'].iat[0]:+.3f}" if len(hit) else f" | {year} n=    0")
        print(line)
    print(f"\n{len(df)} rule evaluations -> {S}/path_rules.csv")


if __name__ == "__main__":
    main()
