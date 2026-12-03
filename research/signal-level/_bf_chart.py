import json, os, glob
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
fm.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

BASE = "/mnt/d/crypto-data/bt_bhist"
IMGD = "/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/binance-full-history/img"
os.makedirs(IMGD, exist_ok=True)
t = pd.read_csv(os.path.join(BASE, "trades.csv.gz"), parse_dates=["close_date"], dtype={"month": str})
t["month"] = t["month"].astype(str).str.zfill(6)
t["year"] = t.close_date.dt.year
A2 = json.load(open(os.path.join(BASE, "analysis2.json")))

# --- y3: yearly EV with 95% CI
g = t.groupby("year").profit_ratio.agg(["size", "mean", "std"])
g["se"] = g["std"] / np.sqrt(g["size"])
g["ev"] = g["mean"] * 100
g["lo"] = (g["mean"] - 1.96 * g["se"]) * 100
g["hi"] = (g["mean"] + 1.96 * g["se"]) * 100
fig, ax = plt.subplots(figsize=(11, 5.6))
x = np.arange(len(g))
cols = ["#2e7d32" if v > 0 else "#c62828" for v in g.ev]
ax.bar(x, g.ev, color=cols, width=0.58, alpha=0.85)
ax.errorbar(x, g.ev, yerr=[g.ev - g.lo, g.hi - g.ev], fmt="none", ecolor="#333", capsize=5, lw=1.5)
for i, (yy, r) in enumerate(g.iterrows()):
    ax.annotate("%+.2f%%" % r.ev, (i, r.ev), textcoords="offset points", xytext=(0, 10 if r.ev >= 0 else -18),
                ha="center", fontsize=10, fontweight="bold")
    ax.annotate("n=%d" % r["size"], (i, 0), textcoords="offset points", xytext=(0, -24 if r.ev >= 0 else 12),
                ha="center", fontsize=8, color="#555")
ax.axhline(0, color="#333", lw=1)
ax.set_xticks(x); ax.set_xticklabels([str(i) for i in g.index])
ax.set_ylabel("每笔平均收益 %（含 95% 置信区间）")
ax.set_title("币安 2020–2026、每月滚动前 200、固定 200 USDT：优势在 2021 年后消失")
ax.grid(axis="y", alpha=.3)
plt.tight_layout(); plt.savefig(os.path.join(IMGD, "y3_yearly_ev.png"), dpi=130); plt.close()

# --- y4: monthly pnl + pool size
mr = t.groupby("month").agg(pnl=("profit_abs", "sum"), n=("profit_abs", "size")).reset_index()
P = json.load(open("/mnt/d/crypto-data/bin_pools_hist.json"))["pools"]
mr["npool"] = [len(P.get(m, [])) for m in mr.month]

# --- y6: EV by pool size bucket (per trade)
t2 = t.merge(pd.DataFrame({"month": list(P.keys()), "npool": [len(v) for v in P.values()]}), on="month", how="left")
t2["nb"] = pd.cut(t2.npool, [0, 50, 100, 150, 200], labels=["≤50", "51-100", "101-150", "151-200"])
gg = t2.groupby("nb", observed=True).profit_ratio.agg(["size", "mean"])
gg["ev"] = gg["mean"] * 100
fig, ax = plt.subplots(figsize=(8, 4.8))
cols6 = ["#2e7d32" if v > 0 else "#c62828" for v in gg.ev]
ax.bar(range(len(gg)), gg.ev, color=cols6, width=.6)
for i, r in enumerate(gg.itertuples()):
    ax.annotate("%+.2f%%" % r.ev, (i, r.ev), textcoords="offset points", xytext=(0, 9 if r.ev >= 0 else -16), ha="center", fontweight="bold")
    ax.annotate("%d 笔" % r.size, (i, 0), xycoords=("data", "axes fraction"), xytext=(0, -30), textcoords="offset points", ha="center", fontsize=8, color="#555")
ax.axhline(0, color="#333", lw=1)
ax.set_xticks(range(len(gg))); ax.set_xticklabels(list(gg.index))
ax.set_ylabel("每笔平均收益 %")
ax.set_title("池子越大，每笔期望越低：满 200 个币时已归零")
ax.grid(axis="y", alpha=.3)
plt.tight_layout(); plt.savefig(os.path.join(IMGD, "y6_poolsize.png"), dpi=130); plt.close()
fig, (a1, a2) = plt.subplots(2, 1, figsize=(13, 7.4), sharex=True, gridspec_kw={"height_ratios": [2, 1]})
x = np.arange(len(mr))
c = ["#2e7d32" if v >= 0 else "#c62828" for v in mr.pnl]
a1.bar(x, mr.pnl, color=c, width=0.8)
a1.axhline(0, color="#333", lw=1)
a1.set_ylabel("当月盈亏（USDT）")
a1.set_title("逐月盈亏（81 个月，50 个为正 = 62%）与当月币池大小")
a1.grid(axis="y", alpha=.3)
a2.plot(x, mr.npool, color="#1565c0", lw=1.6)
a2.set_ylabel("池内币数"); a2.grid(alpha=.3); a2.set_ylim(0, 210)
ticks = [i for i, m in enumerate(mr.month) if m.endswith("01")]
a2.set_xticks(ticks); a2.set_xticklabels([mr.month[i][:4] for i in ticks])
plt.tight_layout(); plt.savefig(os.path.join(IMGD, "y4_monthly_pool.png"), dpi=130); plt.close()

# --- y5: rank bucket heatmap
R = A2["rank_ev"]
years = sorted(R)
buckets = ["1-25", "26-50", "51-100", "101-150", "151-200"]
M = np.full((len(years), len(buckets)), np.nan)
for i, y in enumerate(years):
    for j, b in enumerate(buckets):
        v = R[y].get(b)
        if v is not None: M[i, j] = v
fig, ax = plt.subplots(figsize=(8.6, 4.8))
im = ax.imshow(M, cmap="RdYlGn", vmin=-0.7, vmax=0.7, aspect="auto")
ax.set_xticks(range(len(buckets))); ax.set_xticklabels(buckets)
ax.set_yticks(range(len(years))); ax.set_yticklabels(years)
for i in range(len(years)):
    for j in range(len(buckets)):
        if not np.isnan(M[i, j]):
            ax.text(j, i, "%+.2f" % M[i, j], ha="center", va="center", fontsize=9)
ax.set_xlabel("当月池内成交额排名区间")
ax.set_title("同样在前 200 名里，排名靠前并不更好（每笔 %）")
fig.colorbar(im, ax=ax, shrink=.8)
plt.tight_layout(); plt.savefig(os.path.join(IMGD, "y5_rank_heat.png"), dpi=130); plt.close()
print("charts ok")
print(g.round(3).to_string())
