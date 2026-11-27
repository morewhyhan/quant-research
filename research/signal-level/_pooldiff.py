
import json,pandas as pd,numpy as np,glob,os
p="/mnt/c/Users/why/Desktop/ft_userdata/"
live=json.load(open(p+"quant-research/data/private/live-replica/config.json"))["exchange"]["pair_whitelist"]
pool=json.load(open(p+"quant-research/data/private/cfg_2026_pool.json"))["exchange"]["pair_whitelist"]
L={x.split("/")[0] for x in live}; P={x.split("/")[0] for x in pool}
print("live",len(L),"pool",len(P),"overlap",len(L&P),"live-only",len(L-P),"pool-only",len(P-L))
print("live-only 前20:",sorted(L-P)[:20])
print("pool-only 前20:",sorted(P-L)[:20])
def vol(d,syms):
    out=[]
    for s in syms:
        f=p+f"user_data/data/{d}/futures/{s}_USDT_USDT-5m-futures.feather"
        if not os.path.exists(f): continue
        x=pd.read_feather(f)
        out.append((s,(x.close*x.volume).sum()/1e6))
    return pd.DataFrame(out,columns=["sym","vol_musd"]).sort_values("vol_musd",ascending=False)
for name,d,syms in (("live池(okx_2026_full)",['okx_2026_full'],L),("clean池(okx_2026_pool)",['okx_2026_pool'],P)):
    v=vol(d,syms)
    print(f"\n{name}: n={len(v)} 总成交额 {v.vol_musd.sum()/1e3:.1f}B median {v.vol_musd.median():.0f}M top10占比 {v.vol_musd.head(10).sum()/v.vol_musd.sum()*100:.0f}%")
    print("  top10:",", ".join(v.sym.head(10)))
