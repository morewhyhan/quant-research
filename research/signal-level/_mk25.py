
import json
p=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_2025_prior.json"))
p["strategy"]="E0V1E64_V26_F20_NOFLOOR"
json.dump(p,open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_2025_f20.json","w"),indent=1)
print(len(p["pair_whitelist"]),"pairs, datadir check")
