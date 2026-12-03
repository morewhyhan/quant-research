import os, json
import numpy as np, pandas as pd

TR = "/mnt/d/crypto-data/bt_bhist/trades.csv.gz"
FR = "/mnt/d/crypto-data/funding_all.parquet"
t = pd.read_csv(TR, parse_dates=["open_date", "close_date"], dtype={"month": str})
t["sym"] = t.pair.str.replace("/USDT:USDT", "", regex=False)
f = pd.read_parquet(FR)

# events within (open, close]
f = f.sort_values(["symbol", "calc_time"])
ev_n = np.zeros(len(t), dtype=int)
ev_sum = np.zeros(len(t))
for s, g in t.groupby("sym"):
    fr = f[f.symbol == s]
    if fr.empty: continue
    ct = fr.calc_time.to_numpy()
    rt = fr.rate.to_numpy()
    o = g.open_date.astype("int64").to_numpy() // 10**6
    c = g.close_date.astype("int64").to_numpy() // 10**6
    lo = np.searchsorted(ct, o, side="right")
    hi = np.searchsorted(ct, c, side="right")
    idx = np.where(g.index.isin(g.index))[0]
    for k, i in enumerate(g.index):
        a, b = lo[k], hi[k]
        ev_n[i] = b - a
        if b > a: ev_sum[i] = rt[a:b].sum()

t["n_fund"] = ev_n
t["rate_sum"] = ev_sum
sign = np.where(t.is_short == 1, 1.0, -1.0)      # short receives when rate>0
t["fund_ratio"] = sign * t.rate_sum
t["fund_abs"] = t.stake_amount * t.fund_ratio
t["year"] = t.close_date.dt.year

print("== funding coverage ==")
print("trades %d, with >=1 event %.1f%%, mean events %.2f" % (len(t), (t.n_fund > 0).mean() * 100, t.n_fund.mean()))
print("funding ratio: mean %+.4f%%  median %+.4f%%  p5 %+.4f%%  p95 %+.4f%%" % (
    t.fund_ratio.mean() * 100, t.fund_ratio.median() * 100, t.fund_ratio.quantile(.05) * 100, t.fund_ratio.quantile(.95) * 100))
print("funding USDT total %+.1f" % t.fund_abs.sum())

def scen(slip_bp_per_side=0.0, funding=True):
    r = t.profit_ratio.copy()
    a = t.profit_abs.copy()
    if funding:
        r = r + t.fund_ratio
        a = a + t.fund_abs
    if slip_bp_per_side:
        cost = 2 * slip_bp_per_side / 10000.0
        r = r - cost
        a = a - t.stake_amount * cost
    return r, a

def report(name, r, a):
    d = pd.DataFrame({"year": t.year, "r": r, "a": a})
    out = {}
    eq = 1000 + a.cumsum()
    dd = (eq / eq.cummax() - 1).min() * 100
    print("\n== %s ==  end %.0f  ret %+.1f%%  maxDD %.1f%%  EV %+.3f%%" % (name, eq.iloc[-1], (eq.iloc[-1] / 1000 - 1) * 100, dd, r.mean() * 100))
    print("year   n     pnl     ret(1000)  ret(chain)  EV%")
    prev = 1000.0
    for y, g in d.groupby("year"):
        end = prev + g.a.sum()
        print("%4d %5d %+9.1f   %+8.1f%%  %+9.1f%%  %+.3f" % (y, len(g), g.a.sum(), g.a.sum() / 1000 * 100, (end / prev - 1) * 100, g.r.mean() * 100))
        prev = end
        out[int(y)] = {"n": int(len(g)), "pnl": float(g.a.sum()), "ret1000": float(g.a.sum() / 10), "ret_chain": float((end / prev - 1) * 100), "ev": float(g.r.mean() * 100)}
    out["_total"] = {"end": float(eq.iloc[-1]), "ret": float((eq.iloc[-1] / 1000 - 1) * 100), "dd": float(dd), "ev": float(r.mean() * 100),
                     "fund_pnl": float(t.fund_abs.sum()) if funding else 0.0}
    return out

res = {}
res["base"] = report("base (no funding, backtest fee only)", *scen(0, False))
res["fund"] = report("+ funding", *scen(0, True))
res["fund_slip2"] = report("+ funding + slippage 0.02%/side", *scen(2, True))
res["fund_slip5"] = report("+ funding + slippage 0.05%/side", *scen(5, True))

# funding by year detail
print("\n== funding by year ==")
g = t.groupby("year").agg(n=("fund_ratio", "size"), ev_fund=("fund_ratio", "mean"),
                          share=("n_fund", lambda s: (s > 0).mean()), nev=("n_fund", "mean"))
g["ev_fund"] *= 100
print(g.round(3).to_string())
json.dump(res, open("/mnt/d/crypto-data/bt_bhist/funding_scenarios.json", "w"), indent=1, ensure_ascii=False)
print("SAVED")
