import ccxt, json
from collections import Counter
ex = ccxt.okx({"options":{"defaultType":"swap"},"enableRateLimit":True})
m = ex.load_markets()
swaps = {s:mk for s,mk in m.items() if mk.get("swap") and mk.get("quote")=="USDT"}
cats = Counter(str(mk.get("info",{}).get("instCategory")) for mk in swaps.values())
print("USDT swaps:", len(swaps), "categories:", dict(cats))
block = sorted(s for s,mk in swaps.items()
               if mk.get("info",{}).get("instCategory") not in (None,"1",1))
print("to blacklist:", len(block))
crypto = [s for s in swaps if s not in set(block)]
print("crypto left:", len(crypto))
json.dump(block, open("/tmp/blacklist.json","w"))
cfg = json.load(open("/freqtrade/user_data/config.json"))
old = set(cfg.get("pair_blacklist",[]))
print("old blacklist:", len(old), "already covered:", len(old & set(block)))
cfg["pair_blacklist"] = sorted(old | set(block))
cfg["pairlists"] = [{"method":"VolumePairList","number_assets":200,"sort_key":"quoteVolume",
                     "refresh_period":86400,"lookback_timeframe":"1d","lookback_period":30,
                     "min_value":1000000}]
json.dump(cfg, open("/freqtrade/user_data/config.json","w"), indent=2)
print("new blacklist:", len(cfg["pair_blacklist"]))
