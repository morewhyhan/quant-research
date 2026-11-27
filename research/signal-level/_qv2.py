import ccxt, json
ex=ccxt.okx({"options":{"defaultType":"swap"},"enableRateLimit":True})
tk=ex.fetch_tickers(["PEPE/USDT:USDT","SHIB/USDT:USDT","ETH/USDT:USDT","BTC/USDT:USDT","DOGE/USDT:USDT","SOL/USDT:USDT"])
for s,t in tk.items():
    print("%-16s last=%-12g base=%-14.4g quote=%-14.4g"%(s,t["last"],t.get("baseVolume") or 0,t.get("quoteVolume") or 0))
m=ex.markets
for s in ["PEPE/USDT:USDT","ETH/USDT:USDT"]:
    print(s,"contractSize",m[s].get("contractSize"))
o=ex.fetch_ohlcv("PEPE/USDT:USDT","1d",limit=3)
print("PEPE 1d candles (ts,o,h,l,c,vol):",o)
o2=ex.fetch_ohlcv("ETH/USDT:USDT","1d",limit=3)
print("ETH 1d candles:",o2)
