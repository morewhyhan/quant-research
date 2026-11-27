import ccxt, json
okx=ccxt.okx({"enableRateLimit":True,"options":{"defaultType":"swap"}})
okx.proxies={"http":"http://127.0.0.1:10810","https":"http://127.0.0.1:10810"}
raw=okx.publicGetPublicInstruments({"instType":"SWAP"})
d={x["instId"]:x for x in raw["data"]}
a=d.get("BTC-USDT-SWAP"); b=d.get("SAMSUNG-USDT-SWAP") or d.get("TSLA-USDT-SWAP") or d.get("TQQQ-USDT-SWAP")
print(json.dumps(a,indent=1,ensure_ascii=False))
print("----")
print(json.dumps(b,indent=1,ensure_ascii=False))
