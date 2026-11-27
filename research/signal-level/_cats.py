import ccxt, json
ex = ccxt.okx({"options":{"defaultType":"swap"}, "enableRateLimit":True})
m = ex.load_markets()
rows=[]
for sym, mk in m.items():
    if not mk.get("swap"): continue
    if mk.get("quote")!="USDT": continue
    info = mk.get("info",{})
    cat = info.get("instCategory")
    rows.append((sym, cat, info.get("instId"), mk.get("base")))
from collections import Counter
print("total USDT swaps:", len(rows))
print("categories:", Counter(r[1] for r in rows))
noncrypto=[r[0] for r in rows if r[1]!="1"]
print("non-crypto count:", len(noncrypto))
print(json.dumps(noncrypto))
