
import json
d=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_v3live198.json"))
print(len(d["exchange"]["pair_whitelist"]), d.get("dry_run_wallet"), d["max_open_trades"], d.get("protections"))
