import json,glob,os,copy
cfgdir="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
tpl=json.load(open(os.path.join(cfgdir,"cfg_v3_2026_nolook.json")))
def fmt(ps): return [p.split("_USDT_USDT")[0]+"/USDT:USDT" for p in ps]
for k in [f"M{i:02d}" for i in range(1,13)]:
    v=json.load(open("/mnt/d/crypto-data/mpool25.json"))[k]
    d=f"/mnt/d/crypto-data/v3m25/{k}/futures"
    have={os.path.basename(f).replace("-5m-futures.feather","").replace("_USDT_USDT","") for f in glob.glob(d+"/*.feather")}
    ps=[p for p in v if p in have]
    c=copy.deepcopy(tpl); c["exchange"]["pair_whitelist"]=fmt(ps)
    json.dump(c,open(os.path.join(cfgdir,f"cfg_v3m25_{k}.json"),"w"),indent=1)
mp=json.load(open(os.path.join(cfgdir,"month_pools.json")))
for k,v in sorted(mp.items()):
    d=f"/mnt/d/crypto-data/union_m/M{k[4:6]}/futures"
    have={os.path.basename(f).replace("-5m-futures.feather","").replace("_USDT_USDT","") for f in glob.glob(d+"/*.feather")}
    ps=[p for p in v if p.split("_USDT_USDT")[0] in have]
    c=copy.deepcopy(tpl); c["exchange"]["pair_whitelist"]=fmt(ps)
    json.dump(c,open(os.path.join(cfgdir,f"cfg_v3m26_M{k[4:6]}.json"),"w"),indent=1)
print("sample",json.load(open(os.path.join(cfgdir,"cfg_v3m25_M01.json")))["exchange"]["pair_whitelist"][:4])
print({f"M{i:02d}":len(json.load(open(os.path.join(cfgdir,f"cfg_v3m25_M{i:02d}.json")))["exchange"]["pair_whitelist"]) for i in range(1,13)})