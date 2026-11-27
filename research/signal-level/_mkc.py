import json,os,shutil
base="/mnt/c/Users/why/Desktop/ft_userdata"
src=base+"/quant-research/data/private/live-replica/config.json"
cfg=json.load(open(src))
cfg["dry_run_wallet"]=1000
cfg.pop("protections",None)
cfg["exchange"].pop("pair_whitelist",None)
cfg["exchange"]["pair_whitelist"]=json.load(open(base+"/quant-research/research/signal-level/live_pairs.json"))
out=base+"/quant-research/data/private/cfg_v3live.json"
json.dump(cfg,open(out,"w"),indent=1)
print("wrote",out,"pairs",len(cfg["exchange"]["pair_whitelist"]),"wallet",cfg["dry_run_wallet"])
print("timeframe",cfg.get("timeframe"),"stake_amount",cfg.get("stake_amount"),"tbr",cfg.get("tradable_balance_ratio"))
