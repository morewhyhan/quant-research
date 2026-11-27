import json, ccxt
pub=json.load(open("/freqtrade/user_data/config.json"))
priv=json.load(open("/freqtrade/user_data/config.private.json"))
e=priv.get("exchange",{})
ex=ccxt.okx({"apiKey":e.get("key"),"secret":e.get("secret"),"password":e.get("password"),
             "options":{"defaultType":"swap"},"enableRateLimit":True})
b=ex.fetch_balance()
print("USDT free:", b["free"].get("USDT"), "total:", b["total"].get("USDT"))
print("all non-zero:", {k:v for k,v in b["total"].items() if v})
poss=[p for p in ex.fetch_positions() if float(p.get("contracts") or 0)!=0]
print("open positions:", len(poss))
for p in poss: print("   ",p["symbol"],p["side"],p["contracts"],p.get("unrealizedPnl"))
print("--- last 8 fills ---")
for t in ex.fetch_my_trades(limit=8):
    print("  ",t["datetime"],t["symbol"],t["side"],t["amount"],t["price"])
