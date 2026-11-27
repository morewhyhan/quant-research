
import json,os
p=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_2026_pool.json"))
pools=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/month_pools.json"))
p["strategy"]="E0V1E64_V26_F20_NOFLOOR"
out="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
for k,lst in pools.items():
    q=dict(p)
    q["pair_whitelist"]=[c.replace("_USDT_USDT","")+"/USDT:USDT" for c in lst]
    json.dump(q,open(f"{out}/cfg_m{k}.json","w"),indent=1)
    print(k,len(q["pair_whitelist"]),q["pair_whitelist"][0])
