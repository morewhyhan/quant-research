import glob, os, zipfile, json
import pandas as pd
def load(d, pat="/M*"):
    frames=[]
    for dd in sorted(glob.glob(d+pat)):
        zs=sorted(glob.glob(dd+"/backtest-result-*.zip"), key=os.path.getmtime)
        if not zs: continue
        z=zipfile.ZipFile(zs[-1]); n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x and "meta" not in x][0]
        j=json.loads(z.read(n)); s=j["strategy"][list(j["strategy"])[0]]
        frames.append(pd.DataFrame(s["trades"]))
    t=pd.concat(frames, ignore_index=True); return t
t=load("/mnt/d/crypto-data/bt_bhist")
t["close_date"]=pd.to_datetime(t.close_date, utc=True); t=t[t.close_date.dt.year==2025]
t["month"]=t.close_date.dt.strftime("%Y%m")
D="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
P={("2025%02d"%mm): set(json.load(open(D+"/cfg_20025_M%02d.json"%mm))["exchange"]["pair_whitelist"]) for mm in range(1,13)}
t["in_okx"]=[r.pair in P.get(r.month,set()) for r in t.itertuples()]
tail=t[t.profit_ratio<=-0.13]
out=tail[~tail.in_okx]
print("tails total %d, from non-okx coins %d (%.0f%%), distinct coins %d" % (len(tail), len(out), len(out)/len(tail)*100, out.pair.nunique()))
c=out.groupby("pair").agg(n=("profit_ratio","size"), pnl=("profit_abs","sum")).sort_values("n", ascending=False)
print("top coins by tail count:"); print(c.head(12).round(0).to_string())
print("\ncoins with >=2 tails: %d, their tails %d" % ((c.n>=2).sum(), c[c.n>=2].n.sum()))
# tail rate distribution over coins with >=10 trades in the non-okx set
g=out.groupby("pair").size()
pool=t[~t.in_okx].groupby("pair").agg(n=("profit_ratio","size"), tl=("profit_ratio", lambda s:(s<=-0.13).sum()))
pool["rate"]=pool.tl/pool.n
pp=pool[pool.n>=10]
print("\nnon-okx coins with >=10 trades: %d, tail rate mean %.1f%%, share with 0 tails %.0f%%" % (len(pp), pp.rate.mean()*100, (pp.tl==0).mean()*100))
