import glob, os, zipfile, json
import pandas as pd, numpy as np

def load(d, y=2025, pat="/M*"):
    frames=[]
    for dd in sorted(glob.glob(d+pat)):
        zs=sorted(glob.glob(dd+"/backtest-result-*.zip"), key=os.path.getmtime)
        if not zs: continue
        z=zipfile.ZipFile(zs[-1]); n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x and "meta" not in x][0]
        j=json.loads(z.read(n)); s=j["strategy"][list(j["strategy"])[0]]
        frames.append(pd.DataFrame(s["trades"]))
    t=pd.concat(frames, ignore_index=True); t["close_date"]=pd.to_datetime(t.close_date, utc=True)
    t["month"]=t.close_date.dt.strftime("%Y%m")
    return t[t.close_date.dt.year==y].reset_index(drop=True)

D="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
P={}
for mm in range(1,13):
    c=json.load(open(D+"/cfg_20025_M%02d.json"%mm))
    P["2025%02d"%mm]=set(c["exchange"]["pair_whitelist"])
def in_okx(row):
    return row.pair in P.get(row.month, set())

bn=load("/mnt/d/crypto-data/bt_bhist")
bn["in_okx"]=[in_okx(r) for r in bn.itertuples()]
bn["istail"]=bn.profit_ratio<=-0.13
print("== binance pool 2025: split by whether coin is in OKX's same-month pool ==")
for k,g in bn.groupby("in_okx"):
    print(" in_okx=%-5s n=%4d  tail=%3d (%.1f%%)  EV=%+.3f%%  pnl=%+.0f  stop=%d" % (
        k, len(g), g.istail.sum(), g.istail.mean()*100, g.profit_ratio.mean()*100, g.profit_abs.sum(), (g.exit_reason=="stop_loss").sum()))

ok=load("/mnt/d/crypto-data/bt_fx200", pat="/y25M*")
ok["istail"]=ok.profit_ratio<=-0.13
print("\n== okx pool 2025: n=%d tail=%d (%.1f%%) EV=%+.3f%%" % (len(ok), ok.istail.sum(), ok.istail.mean()*100, ok.profit_ratio.mean()*100))

# per-coin tail rate, coins traded >=10 times on both venues
def percoin(t):
    g=t.groupby("pair").agg(n=("istail","size"), ntail=("istail","sum"), ev=("profit_ratio","mean"))
    g["rate"]=g.ntail/g.n
    return g[g.n>=10]
a=percoin(bn); b=percoin(ok)
j=a.join(b, lsuffix="_bn", rsuffix="_ok", how="inner")
print("\n== same coin, both venues (>=10 trades each): %d coins ==" % len(j))
print(" tail rate: binance %.1f%%  okx %.1f%%  corr %.3f" % (j.rate_bn.mean()*100, j.rate_ok.mean()*100, j.rate_bn.corr(j.rate_ok)))
print(" EV: corr %.3f" % j.ev_bn.corr(j.ev_ok))
print(j[["n_bn","ntail_bn","rate_bn","n_ok","ntail_ok","rate_ok"]].sort_values("n_bn", ascending=False).head(12).round(3).to_string())

# tail rate vs number of distinct coins traded that month
print("\n== monthly: coins traded vs tail count ==")
m=bn.groupby("month").agg(trades=("istail","size"), coins=("pair","nunique"), ntail=("istail","sum"))
m["rate"]=m.ntail/m.trades*100
print(m.round(2).to_string())
