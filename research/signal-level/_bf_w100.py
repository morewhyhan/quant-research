import json, copy
BASE = json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_bf200_M202501.json"))
P = json.load(open("/mnt/d/crypto-data/bin_pools_hist.json"))["pools"]
OUT = "/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
for m in sorted(P):
    if not m.startswith("2025"): continue
    c = copy.deepcopy(BASE)
    c["bot_name"] = "bin_fixed200_w100_" + m
    c["exchange"]["pair_whitelist"] = [s + "/USDT:USDT" for s in P[m][:100]]
    c["exchange"]["pair_blacklist"] = []
    c["exchange"]["_ft_has_params"] = {"uses_leverage_tiers": False}
    json.dump(c, open(OUT + "/cfg_bf100_M" + m + ".json", "w"), indent=1)
    print(m, len(c["exchange"]["pair_whitelist"]))
