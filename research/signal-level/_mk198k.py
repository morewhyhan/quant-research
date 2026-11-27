
import json
d=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_v3live198.json"))
d["dry_run_wallet"]=1000
json.dump(d,open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_v3live198k.json","w"),indent=2)
print("ok",len(d["exchange"]["pair_whitelist"]),d["dry_run_wallet"])
