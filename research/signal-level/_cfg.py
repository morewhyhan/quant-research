import json
c = json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/v26-study/config-2x2-fixed.json"))
print({k: v for k, v in c.items() if k not in ("exchange", "pairs")})
print("n pairs", len(c["exchange"]["pair_whitelist"]))
print(c["exchange"].get("pair_whitelist")[:3])
print("datadir", c.get("datadir"), "trademode", c.get("trading_mode"))
