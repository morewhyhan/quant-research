import json
B="/mnt/c/Users/why/Desktop/ft_userdata"
c=json.load(open(f"{B}/quant-research/data/private/live-replica/config.json"))
print("keys",list(c.keys()))
print("exchange",list(c["exchange"].keys()))
print("stake",c.get("stake_amount"),c.get("dry_run_wallet"),c.get("max_open_trades"))
print("prot",c.get("protections"))
print("wl",len(c["exchange"]["pair_whitelist"]))
print(json.dumps({k:v for k,v in c.items() if k not in ["exchange"]})[:600])
