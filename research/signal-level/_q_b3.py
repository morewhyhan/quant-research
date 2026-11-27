import json
B="/mnt/c/Users/why/Desktop/ft_userdata"
base=json.load(open(f"{B}/quant-research/data/private/live-replica/config.json"))
p=json.load(open("/mnt/d/crypto-data/pools.json"))
def mk(out,wl,strat):
    c=json.loads(json.dumps(base))
    c["exchange"]["pair_whitelist"]=[f"{b}/USDT:USDT" for b in wl]
    c["dry_run_wallet"]=1000.0
    c["strategy"]=strat
    c.pop("api_server",None)
    json.dump(c,open(out,"w"),indent=1)
    print(out,len(c["exchange"]["pair_whitelist"]))
mk(f"{B}/quant-research/data/private/cfg_2025_prior.json",p["w25"],"E0V1E64_V26_F40_FINAL")
mk(f"{B}/quant-research/data/private/cfg_2026_prior.json",p["w26"],"E0V1E64_V26_F40_FINAL")
