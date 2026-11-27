import json,glob,os
for pat in ["cfg_20025_M*.json","cfg_20026_M*.json"]:
    for f in sorted(glob.glob("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/"+pat)):
        d=json.load(open(f))
        wl=d["exchange"]["pair_whitelist"]
        print(os.path.basename(f), len(wl), "timerange" , d.get("timerange","-"), "wallet", d.get("dry_run_wallet"), "strat", d.get("strategy"))
