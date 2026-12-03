import glob, os, json, zipfile
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
font_manager.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

BASE = "/mnt/d/crypto-data/bt_bhist"
IMG = "/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/binance-full-history/img"
os.makedirs(IMG, exist_ok=True)

frames, missing = [], []
months = sorted(os.path.basename(p)[1:] for p in glob.glob(os.path.join(BASE, "M*")) if os.path.isdir(p))
for m in months:
    zs = sorted(glob.glob(os.path.join(BASE, "M" + m, "backtest-result-*.zip")), key=os.path.getmtime)
    if not zs:
        missing.append(m); continue
    z = zipfile.ZipFile(zs[-1])
    names = [n for n in z.namelist() if n.endswith(".json") and "config" not in n and "meta" not in n]
    j = json.loads(z.read(names[0]))
    st = j["strategy"][list(j["strategy"])[0]]
    t = pd.DataFrame(st["trades"])
    if t.empty:
        missing.append(m); continue
    t["month"] = m
    frames.append(t)

if not frames:
    print("NO DATA"); raise SystemExit(1)

t = pd.concat(frames, ignore_index=True)
t["close_date"] = pd.to_datetime(t.close_date, utc=True)
t["open_date"] = pd.to_datetime(t.open_date, utc=True)
t = t.sort_values("close_date").reset_index(drop=True)
t["year"] = t.close_date.dt.year
t["equity"] = 1000 + t.profit_abs.cumsum()
peak = t["equity"].cummax()
t["dd"] = t["equity"] / peak - 1

def stats(g):
    eq = 1000 + g.profit_abs.cumsum()
    dd = (eq / eq.cummax() - 1).min()
    return pd.Series({
        "n": len(g),
        "pnl": g.profit_abs.sum(),
        "final": eq.iloc[-1],
        "ret_pct": (eq.iloc[-1] / 1000 - 1) * 100,
        "dd_pct": dd * 100,
        "ev_pct": g.profit_ratio.mean() * 100,
        "sd_pct": g.profit_ratio.std() * 100,
        "win_pct": (g.profit_abs > 0).mean() * 100,
        "avg_win": g.loc[g.profit_abs > 0, "profit_ratio"].mean() * 100,
        "avg_loss": g.loc[g.profit_abs <= 0, "profit_ratio"].mean() * 100,
        "coins": g.pair.nunique(),
        "stake_mean": g.stake_amount.mean(),
    })

yearly = t.groupby("year").apply(stats, include_groups=False)
print("=== YEARLY ===")
print(yearly.round(2).to_string())
print("missing months:", missing)

t["q"] = t.close_date.dt.to_period("Q").astype(str)
quarterly = t.groupby("q").apply(stats, include_groups=False)
monthly = t.groupby("month").apply(stats, include_groups=False)

ex = t.groupby("exit_reason").agg(n=("profit_abs", "size"), pnl=("profit_abs", "sum"),
                                  ev=("profit_ratio", "mean"))
ex["ev"] = ex.ev * 100
ex = ex.sort_values("pnl", ascending=False)
print("=== EXIT ===")
print(ex.round(1).to_string())

tot = stats(t)
print("=== TOTAL ===")
print(tot.round(2).to_string())

summary = {
    "total": {k: float(v) for k, v in tot.items()},
    "yearly": {str(k): {kk: float(vv) for kk, vv in v.items()} for k, v in yearly.iterrows()},
    "quarterly": {str(k): {kk: float(vv) for kk, vv in v.items()} for k, v in quarterly.iterrows()},
    "monthly": {str(k): {kk: float(vv) for kk, vv in v.items()} for k, v in monthly.iterrows()},
    "exit": {str(k): {"n": int(v.n), "pnl": float(v.pnl), "ev": float(v.ev)} for k, v in ex.iterrows()},
    "missing": missing,
    "n_months": len(months),
}
json.dump(summary, open(os.path.join(BASE, "summary.json"), "w"), indent=1, ensure_ascii=False)
cols = ["pair", "open_date", "close_date", "is_short", "profit_ratio", "profit_abs", "stake_amount", "exit_reason", "enter_tag", "month", "year"]
t[[c for c in cols if c in t.columns]].to_csv(os.path.join(BASE, "trades.csv.gz"), index=False, compression="gzip")

# ---- charts
x = t.close_date.values
fig, ax = plt.subplots(2, 1, figsize=(12, 7), sharex=True, gridspec_kw={"height_ratios": [3, 1]})
ax[0].plot(x, t["equity"].values, color="#b03a2e", lw=1.2)
ax[0].axhline(1000, color="gray", ls=":", lw=1)
ax[0].set_yscale("log")
ax[0].set_ylabel("账户权益（USDT，对数）")
ax[0].set_title("币安全历史：每月滚动前 200 币池，固定 200 USDT（1,000 起）  终值 %.0f（%+.0f%%）  最大回撤 %.1f%%" % (tot.final, tot.ret_pct, tot.dd_pct), fontsize=11)
ax[0].annotate("%.0f" % t["equity"].iloc[-1], (x[-1], t["equity"].iloc[-1]), xytext=(6, 0), textcoords="offset points", fontsize=9)
ax[0].grid(alpha=.25, which="both")
ax[1].fill_between(x, t.dd.values * 100, 0, color="#5d6d7e", alpha=.55)
ax[1].set_ylabel("回撤 %")
ax[1].grid(alpha=.25)
for yy in range(int(t.year.min()), int(t.year.max()) + 1):
    ax[0].axvline(pd.Timestamp(f"{yy}-01-01", tz="UTC"), color="gray", lw=.6, alpha=.5)
    ax[1].axvline(pd.Timestamp(f"{yy}-01-01", tz="UTC"), color="gray", lw=.6, alpha=.5)
plt.tight_layout(); plt.savefig(IMG + "/y1_equity_dd.png", dpi=140); plt.close()

fig, ax = plt.subplots(1, 2, figsize=(12, 4))
yr = yearly.index.astype(int)
ax[0].bar(yr, yearly.ret_pct.values, color=["#2e7d32" if v > 0 else "#c0392b" for v in yearly.ret_pct.values])
ax[0].set_title("每年收益率 %（1000 起，年内按固定 200 累计）", fontsize=10)
ax[0].axhline(0, color="k", lw=.8); ax[0].grid(axis="y", alpha=.3)
for i, v in enumerate(yearly.ret_pct.values):
    ax[0].annotate("%+.0f%%" % v, (yr[i], v), ha="center", va="bottom" if v > 0 else "top", fontsize=8)
ax[1].bar(yr, yearly.ev_pct.values, color="#34495e")
ax[1].set_title("每笔平均收益 %", fontsize=10)
ax[1].axhline(0, color="k", lw=.8); ax[1].grid(axis="y", alpha=.3)
for i, v in enumerate(yearly.ev_pct.values):
    ax[1].annotate("%+.3f" % v, (yr[i], v), ha="center", va="bottom" if v > 0 else "top", fontsize=8)
plt.tight_layout(); plt.savefig(IMG + "/y2_yearly.png", dpi=140); plt.close()

print("CHARTS OK")
