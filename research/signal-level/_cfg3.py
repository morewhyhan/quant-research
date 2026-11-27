import json
c=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/live-replica/config.json"))
print(json.dumps({k:c[k] for k in ["pairlists","tradable_balance_ratio","stake_amount","max_open_trades","dry_run_wallet","trading_mode","margin_mode"] if k in c},indent=1)[:800])
print("exchange keys", list(c["exchange"].keys()))
print("protections", c.get("protections"))
