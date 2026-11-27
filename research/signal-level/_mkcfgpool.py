
import json,glob,os
p="/mnt/c/Users/why/Desktop/ft_userdata/"
d=json.load(open(p+"quant-research/data/private/cfg_2026_prior.json"))
have=set(os.path.basename(f).split("-")[0].replace("_USDT_USDT","") for f in glob.glob(p+"user_data/data/okx_2026_pool/futures/*-5m-futures.feather"))
w=[x for x in d["exchange"]["pair_whitelist"] if x.split("/")[0] in have]
d["exchange"]["pair_whitelist"]=w
d["dry_run_wallet"]=1000
json.dump(d,open(p+"quant-research/data/private/cfg_2026_pool.json","w"),indent=2)
print("pairs",len(w),w[:3])
