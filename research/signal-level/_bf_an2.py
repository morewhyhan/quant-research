import json, os
import numpy as np, pandas as pd
from scipy import stats

BASE = "/mnt/d/crypto-data/bt_bhist"
t = pd.read_csv(os.path.join(BASE, "trades.csv.gz"), parse_dates=["close_date"], dtype={"month": str})
t["month"] = t["month"].astype(str).str.zfill(6)
t = t.sort_values("close_date").reset_index(drop=True)
t["year"] = t.close_date.dt.year
P = json.load(open("/mnt/d/crypto-data/bin_pools_hist.json"))["pools"]

# within-month pool rank of each coin
rank = {}
for m, syms in P.items():
    for i, s in enumerate(syms):
        rank[(m, s + "/USDT:USDT")] = i + 1
t["rank"] = [rank.get((m, p), np.nan) for m, p in zip(t.month, t.pair)]
print("rank coverage %.1f%%" % (t["rank"].notna().mean() * 100))

t["b"] = pd.cut(t["rank"], [0, 25, 50, 100, 150, 200], labels=["1-25", "26-50", "51-100", "101-150", "151-200"])
piv = t.pivot_table(index="year", columns="b", values="profit_ratio", aggfunc="mean", observed=True) * 100
cnt = t.pivot_table(index="year", columns="b", values="profit_ratio", aggfunc="size", observed=True)
print("\n== EV% by pool rank bucket ==")
print(piv.round(3).to_string())
print("\n== n ==")
print(cnt.to_string())

# month-level: EV vs pool size
m = t.groupby("month").profit_ratio.agg(["size", "mean"])
m["npool"] = [len(P.get(k, [])) for k in m.index]
m["ev"] = m["mean"] * 100
m["year"] = [int(k[:4]) for k in m.index]
print("\ncorr(month pool size, month EV) all: %.3f" % m.npool.corr(m.ev))
for lo, hi in [(2020, 2021), (2022, 2026)]:
    s = m[(m.year >= lo) & (m.year <= hi)]
    print("  %d-%d: corr %.3f (n=%d)" % (lo, hi, s.npool.corr(s.ev), len(s)))

# regression EV ~ year + log(npool), weighted by trades
import numpy.linalg as la
X = np.column_stack([np.ones(len(m)), m.year - 2020, np.log(m.npool)])
w = m["size"].values
W = np.sqrt(w)
beta, *_ = la.lstsq(X * W[:, None], m.ev.values * W, rcond=None)
resid = m.ev.values - X @ beta
s2 = (resid ** 2 * w).sum() / (w.sum() - 3)
cov = s2 * la.inv((X * w[:, None]).T @ X)
se = np.sqrt(np.diag(cov))
print("\n== WLS: EV(month) ~ 1 + (year-2020) + log(npool) ==")
for nm, b, s in zip(["const", "year", "log(npool)"], beta, se):
    print("  %-10s %+.4f  se %.4f  t %+.2f" % (nm, b, s, b / s))

# does the same effect hold inside each year? (pool size varies 10..200 early)
print("\n== mean EV by pool-size bucket ==")
m["nb"] = pd.cut(m.npool, [0, 50, 100, 150, 200], labels=["<=50", "51-100", "101-150", "151-200"])
print(m.groupby("nb", observed=True).apply(lambda g: pd.Series({"months": len(g), "ev": g.ev.mean(), "trades": g["size"].sum()}), include_groups=False).round(3).to_string())

# per-trade version: EV by pool size bucket
t2 = t.merge(m[["npool"]], left_on="month", right_index=True)
t2["nb"] = pd.cut(t2.npool, [0, 50, 100, 150, 200], labels=["<=50", "51-100", "101-150", "151-200"])
print("\n== per-trade EV by pool size bucket ==")
print(t2.groupby("nb", observed=True).profit_ratio.agg(["size", "mean"]).assign(mean=lambda d: d["mean"] * 100).round(3).to_string())

json.dump({"rank_ev": {str(i): {str(c): (None if pd.isna(v) else float(v)) for c, v in r.items()} for i, r in piv.iterrows()},
           "rank_n": {str(i): {str(c): int(v) for c, v in r.items() if not pd.isna(v)} for i, r in cnt.iterrows()},
           "wls": {"beta": beta.tolist(), "se": se.tolist()},
           "corr_poolsize_ev": {"all": float(m.npool.corr(m.ev)),
                                "2020_2021": float(m[(m.year <= 2021)].npool.corr(m[(m.year <= 2021)].ev)),
                                "2022_2026": float(m[(m.year >= 2022)].npool.corr(m[(m.year >= 2022)].ev))}},
          open(os.path.join(BASE, "analysis2.json"), "w"), indent=1)
print("SAVED2")
