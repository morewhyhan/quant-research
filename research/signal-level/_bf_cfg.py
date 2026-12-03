import json, copy
BASE = json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_b200_25_M01.json"))
P = json.load(open("/mnt/d/crypto-data/bin_pools_hist.json"))["pools"]
OUT = "/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
PROXY = "http://127.0.0.1:10810"
for m, syms in sorted(P.items()):
    c = copy.deepcopy(BASE)
    c["bot_name"] = "bin_fixed200_hist_" + m
    c["exchange"]["name"] = "binance"
    c["exchange"]["ccxt_config"] = {"options": {"defaultType": "swap"}, "enableRateLimit": True, "timeout": 60000}
    c["exchange"]["ccxt_async_config"] = {"options": {"defaultType": "swap"}, "aiohttp_trust_env": True,
                                          "enableRateLimit": True, "aiohttp_proxy": PROXY, "timeout": 60000}
    c["exchange"]["pair_whitelist"] = [s + "/USDT:USDT" for s in syms]
    c["exchange"]["pair_blacklist"] = []
    # 关闭杠杆档位校验：档位只能从交易所实时拉取，已下架/代币化股票会缺失导致整段回测报错；
    # 本策略有效杠杆 ≤1x，不会触发强平，关掉不改变结果（已用 2024-01 对照验证）。
    c["exchange"]["_ft_has_params"] = {"uses_leverage_tiers": False}
    json.dump(c, open(OUT + "/cfg_bf200_M" + m + ".json", "w"), indent=1)
print("cfg written", len(P))
