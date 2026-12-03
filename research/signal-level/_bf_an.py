import json, os
import numpy as np, pandas as pd
from scipy import stats
import pyarrow.feather as feather

BASE = "/mnt/d/crypto-data/bt_bhist"
t = pd.read_csv(os.path.join(BASE, "trades.csv.gz"), parse_dates=["open_date", "close_date"])
t = t.sort_values("close_date").reset_index(drop=True)
t["year"] = t.close_date.dt.year
R = t.profit_ratio.values
t["equity"] = 1000 + t.profit_abs.cumsum()

print("== n, span ==")
print(len(t), t.close_date.min(), t.close_date.max())
print("== overall ==")
print("mean %.4f%%  sd %.4f%%  t=%.2f  p=%.4f" % (R.mean()*100, R.std()*100, R.mean()/(R.std()/np.sqrt(len(R))), stats.ttest_1samp(R,0).pvalue))
print("skew %.2f kurt %.2f" % (stats.skew(R), stats.kurtosis(R)))

# bootstrap CI of mean
rng = np.random.default_rng(7)
bs = rng.choice(R, size=(4000, len(R)), replace=True).mean(axis=1)
print("EV boot 95%% CI: [%.3f%%, %.3f%%]" % (np.percentile(bs,2.5)*100, np.percentile(bs,97.5)*100))

rows = []
for y, g in t.groupby("year"):
    r = g.profit_ratio.values
    gp = g.loc[g.profit_abs > 0, "profit_abs"].sum(); gl = -g.loc[g.profit_abs <= 0, "profit_abs"].sum()
    eq = 1000 + g.profit_abs.cumsum(); dd = (eq/eq.cummax()-1).min()
    se = r.std()/np.sqrt(len(r))
    rows.append(dict(year=y, n=len(r), pnl=g.profit_abs.sum(), ev=r.mean()*100, se=se*100,
                     t=r.mean()/se, p=stats.ttest_1samp(r,0).pvalue, sd=r.std()*100,
                     win=(g.profit_abs>0).mean()*100, aw=g.loc[g.profit_abs>0,"profit_ratio"].mean()*100,
                     al=g.loc[g.profit_abs<=0,"profit_ratio"].mean()*100,
                     pf=gp/gl, dd=dd*100, coins=g.pair.nunique(), months=g.month.nunique()))
y = pd.DataFrame(rows).set_index("year")
print("\n== yearly ==\n", y.round(3).to_string())

# is EV the same across years?
groups = [g.profit_ratio.values for _, g in t.groupby("year")]
print("\nKruskal-Wallis across years: H=%.1f p=%.3g" % stats.kruskal(*groups))
print("Spearman(year, EV): rho=%.2f p=%.3f" % stats.spearmanr(y.index, y.ev))

# quarterly
t["q"] = t.close_date.dt.to_period("Q").astype(str)
q = t.groupby("q").profit_ratio.agg(["size", "mean"])
q["mean"] *= 100
print("\n== quarters (n, ev%) ==")
print(q.round(3).to_string())

# monthly equity series
me = t.set_index("close_date").profit_abs.resample("ME").sum()
eqm = 1000 + me.cumsum()
mr = eqm.pct_change().dropna()
print("\n== monthly ==")
print("months %d, positive %d (%.0f%%), worst %.2f%%, best %.2f%%" % (len(mr), (mr>0).sum(), (mr>0).mean()*100, mr.min()*100, mr.max()*100))
print("Sharpe(monthly*sqrt12) %.2f  Sortino %.2f" % (mr.mean()/mr.std()*np.sqrt(12), mr.mean()/mr[mr<0].std()*np.sqrt(12)))
streak = cur = 0
for v in mr.values:
    cur = cur+1 if v <= 0 else 0
    streak = max(streak, cur)
print("longest losing-month streak:", streak)

# tails
s = pd.Series(R)
print("\n== tails ==")
for pct in (0.01, 0.05, 0.10):
    k = int(len(s)*pct)
    top = s.nlargest(k).sum(); bot = s.nsmallest(k).sum()
    print("top %.0f%% contrib %+.1f (%.0f%% of gross profit)  bottom %.0f%% %+.1f" % (pct*100, top*100, top*100/ s[s>0].sum()*100, pct*100, bot*100))
print("best trade %.1f%%  worst %.1f%%" % (s.max()*100, s.min()*100))
coin = t.groupby("pair").profit_abs.sum().sort_values(ascending=False)
print("coins traded %d, pnl>0 %d (%.0f%%), top10 share %.0f%%, top10 pnl %.0f" % (len(coin), (coin>0).sum(), (coin>0).mean()*100, coin.head(10).sum()/coin.sum()*100, coin.head(10).sum()))
print("worst 5 coins:\n", coin.tail(5).round(1).to_string())

# BTC monthly for correlation
btc = feather.read_table("/mnt/d/crypto-data/binance-um-5m/futures/BTC_USDT_USDT-5m-futures.feather", columns=["date","close"]).to_pandas()
btc["date"] = pd.to_datetime(btc["date"])
btc = btc.set_index("date").close.resample("ME").last()
br = btc.pct_change().dropna()
j = pd.concat([mr.rename("st"), br.rename("btc")], axis=1).dropna()
print("\n== vs BTC == monthly corr %.2f (n=%d)" % (j.st.corr(j.btc), len(j)))
up = j[j.btc>0].st; dn = j[j.btc<=0].st
print("BTC up months: %d, strategy mean %.2f%%; down: %d, mean %.2f%%" % (len(up), up.mean()*100, len(dn), dn.mean()*100))

# pool diagnostics
P = json.load(open("/mnt/d/crypto-data/bin_pools_hist.json"))
st = pd.DataFrame(P["stats"]).T
st.index.name = "month"
print("\n== pool ==")
print("pool size: min %d, median %d, max %d" % (st.n.astype(int).min(), st.n.astype(int).median(), st.n.astype(int).max()))
print("months with pool<200:", (st.n.astype(int)<200).sum())
print(st[st.n.astype(int)<200][["n","cand"]].to_string())

out = dict(overall=dict(n=int(len(t)), ev=float(R.mean()*100), sd=float(R.std()*100),
                        t=float(R.mean()/(R.std()/np.sqrt(len(R)))), p=float(stats.ttest_1samp(R,0).pvalue),
                        ci=[float(np.percentile(bs,2.5)*100), float(np.percentile(bs,97.5)*100)],
                        final=float(t.equity.iloc[-1]), maxdd=float((t.equity/t.equity.cummax()-1).min()*100)),
           yearly={int(i): {k: float(v) for k, v in r.items()} for i, r in y.iterrows()},
           monthly=dict(n_months=int(len(mr)), pos=int((mr>0).sum()), worst=float(mr.min()*100), best=float(mr.max()*100),
                        sharpe=float(mr.mean()/mr.std()*np.sqrt(12)), sortino=float(mr.mean()/mr[mr<0].std()*np.sqrt(12)),
                        streak=int(streak), corr_btc=float(j.st.corr(j.btc))))
json.dump(out, open(os.path.join(BASE, "analysis.json"), "w"), indent=1)
pd.DataFrame({"month": mr.index.astype(str), "ret": mr.values}).to_csv(os.path.join(BASE, "monthly_returns.csv"), index=False)
print("\nSAVED")
