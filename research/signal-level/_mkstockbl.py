import ccxt, json, os
okx=ccxt.okx({"enableRateLimit":True,"options":{"defaultType":"swap"}})
okx.proxies={"http":"http://127.0.0.1:10810","https":"http://127.0.0.1:10810"}
m=okx.load_markets()
sw=[x for x in m.values() if x.get("swap") and x.get("quote")=="USDT" and x.get("linear")]
print("okx swap usdt:",len(sw))
bn=ccxt.binance({"enableRateLimit":True,"options":{"defaultType":"future"}})
bn.proxies={"http":"http://127.0.0.1:10810","https":"http://127.0.0.1:10810"}
try:
    bm=bn.load_markets()
    bbase={x["base"] for x in bm.values() if x.get("swap") and x.get("quote")=="USDT"}
    print("binance um bases:",len(bbase))
except Exception as e:
    print("binance fail",e); bbase=set()
if bbase:
    okb={x["base"] for x in sw}
    stocks=sorted(okb-bbase)
    print("okx-only (可能代币化股票/OKX独家):",len(stocks))
    print(stocks[:80])
    json.dump(stocks,open("/tmp/okx_only.json","w"))
    json.dump(sorted(okb&bbase),open("/tmp/crypto_bases.json","w"))
