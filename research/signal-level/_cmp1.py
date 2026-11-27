import json,os
base="/mnt/c/Users/why/Desktop/ft_userdata"
a=set(json.load(open(base+"/quant-research/research/signal-level/live_pairs.json")))
c=json.load(open(base+"/quant-research/data/private/live-replica/config.json"))
b=set(c["exchange"]["pair_whitelist"])
print("live",len(a),"cfg",len(b),"same",len(a&b))
print("only_live",sorted(a-b)[:10])
print("only_cfg",sorted(b-a)[:10])
d=base+"/user_data/data/okx_2026_full/futures"
have={f.split("-5m-futures.feather")[0].replace("_","") for f in os.listdir(d) if f.endswith("-5m-futures.feather")}
print("datadir pairs",len(have))
lp=[p.replace("/USDT:USDT","").replace("/","") for p in a]
miss=[p for p in lp if p not in have]
print("live pairs missing data",len(miss),sorted(miss)[:10])
