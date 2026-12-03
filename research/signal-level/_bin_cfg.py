import json, copy
BASE = json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_20025_M01.json"))
POOL = json.load(open("/mnt/d/crypto-data/bin_pools_2025.json"))["pools"]
OUT = "/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
PROXY = "http://127.0.0.1:10810"
for m, syms in POOL.items():
    c = copy.deepcopy(BASE)
    c["bot_name"] = "bin_fixed200_" + m
    c["exchange"]["name"] = "binance"
    c["exchange"]["ccxt_config"] = {
        "options": {"defaultType": "swap"},
        "enableRateLimit": True,
        "timeout": 60000,
    }
    c["exchange"]["ccxt_async_config"] = {
        "options": {"defaultType": "swap"},
        "aiohttp_trust_env": True,
        "enableRateLimit": True,
        "aiohttp_proxy": PROXY,
        "timeout": 60000,
    }
    c["exchange"]["pair_whitelist"] = [f"{s}/USDT:USDT" for s in syms]
    c["exchange"].pop("pair_blacklist", None)
    c["exchange"]["pair_blacklist"] = []
    p = f"{OUT}/cfg_b200_25_M{m[4:]}.json"
    json.dump(c, open(p, "w"), indent=1)
    print(p, len(c["exchange"]["pair_whitelist"]))
