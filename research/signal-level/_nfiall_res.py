import json, zipfile, glob, os
import pandas as pd, numpy as np

z = sorted(glob.glob("/mnt/d/crypto-data/bt_nfi_all/backtest-result-*.zip"))[-1]
print("zip", z)
with zipfile.ZipFile(z) as zf:
    name = [n for n in zf.namelist() if n.endswith(".json") and "meta" not in n][0]
    d = json.loads(zf.read(name))
st = d["strategy"]
sk = list(st.keys())[0]
s = st[sk]
print("strategy", sk)
print("keys", [k for k in s.keys()][:40])
t = pd.DataFrame(s["trades"])
if len(t) == 0:
    print("NO TRADES"); raise SystemExit
for c in ("open_date","close_date"):
    t[c] = pd.to_datetime(t[c], utc=True)
t = t.sort_values("close_date").reset_index(drop=True)
print("n", len(t), "range", t.open_date.min(), t.close_date.max())
print("total profit_abs %.2f  profit_ratio_mean %.4f%%" % (t.profit_abs.sum(), t.profit_ratio.mean()*100))
print("wins %d losses %d winrate %.1f%%" % ((t.profit_abs>0).sum(), (t.profit_abs<=0).sum(), (t.profit_abs>0).mean()*100))
gw = t.loc[t.profit_abs>0,"profit_abs"].sum(); gl = -t.loc[t.profit_abs<=0,"profit_abs"].sum()
print("gross win %.2f gross loss %.2f PF %.3f" % (gw, gl, gw/gl if gl else np.nan))
print("avg win %.2f%% avg loss %.2f%%" % (t.loc[t.profit_abs>0,"profit_ratio"].mean()*100, t.loc[t.profit_abs<=0,"profit_ratio"].mean()*100))
eq = 1000 + t.profit_abs.cumsum()
peak = eq.cummax()
print("end equity %.2f  maxDD %.2f%%  peak %.2f" % (eq.iloc[-1], ((eq-peak)/peak).min()*100, eq.max()))
print("stake mean %.1f" % t.stake_amount.mean())
print()
print("== per year ==")
t["y"] = t.close_date.dt.year
rows=[]
for y,g in t.groupby("y"):
    e0 = 1000 + t.loc[t.y<y,"profit_abs"].sum()
    e1 = e0 + g.profit_abs.sum()
    gwl = -g.loc[g.profit_abs<=0,"profit_abs"].sum(); gww = g.loc[g.profit_abs>0,"profit_abs"].sum()
    rows.append(dict(year=y, n=len(g), pnl=round(g.profit_abs.sum(),2), ret=round(g.profit_abs.sum()/e0*100,1),
                     pf=round(gww/gwl,3) if gwl else np.nan, win=round((g.profit_abs>0).mean()*100,1),
                     avg=round(g.profit_ratio.mean()*100,3), curve_end=round(e1,1), coins=g.pair.nunique()))
print(pd.DataFrame(rows).to_string(index=False))
print()
print("== per coin ==")
pc = t.groupby("pair").agg(n=("profit_abs","size"), pnl=("profit_abs","sum"), avg=("profit_ratio","mean")).sort_values("pnl",ascending=False)
pc["avg"] = (pc["avg"]*100).round(3); pc["pnl"]=pc["pnl"].round(2)
print(pc.to_string())
print()
print("== exits ==")
ex = t.groupby("exit_reason").agg(n=("profit_abs","size"), pnl=("profit_abs","sum"), avg=("profit_ratio","mean")).sort_values("pnl",ascending=False)
ex["avg"]=(ex["avg"]*100).round(3); ex["pnl"]=ex["pnl"].round(2)
print(ex.to_string())
print()
print("== monthly ==")
m = t.set_index("close_date").resample("1ME").agg(pnl=("profit_abs","sum"), n=("profit_abs","size"))
print(m.to_string())
