import json,os
p="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/live-replica/config.json"
c=json.load(open(p))
print("keys",list(c.keys()))
print("wallet",c.get("dry_run_wallet"),"mot",c.get("max_open_trades"))
wl=c["exchange"].get("pair_whitelist") or c.get("pair_whitelist")
print("wl",len(wl) if wl else None, (wl or [])[:3])
print("stake",c.get("stake_amount"),c.get("stake_currency"),"tf",c.get("timeframe"),"prot",len(c.get("protections",[])))
d="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/strategies/e0v1e/v26-2x2/live-replica"
print(os.listdir(d))
