import ccxt, numpy as np
ex=ccxt.okx({"options":{"defaultType":"swap"},"enableRateLimit":True})
syms=["PEPE/USDT:USDT","SHIB/USDT:USDT","BONK/USDT:USDT","DOGE/USDT:USDT","FLOKI/USDT:USDT","PUMP/USDT:USDT","XRP/USDT:USDT","TRX/USDT:USDT","AKE/USDT:USDT","ADA/USDT:USDT","ETH/USDT:USDT","BTC/USDT:USDT","SOL/USDT:USDT"]
rows=[]
for s in syms:
    o=ex.fetch_ohlcv(s,"1d",limit=30)
    a=np.array(o,float)
    cs=ex.markets[s]["contractSize"]
    vol=a[:,5].sum(); px=a[:,4].mean()
    rows.append((s, vol, vol*px, vol*px*cs, cs))
print("%-16s %12s %14s %16s %10s"%("pair","sumVol","vol*px","vol*px*cs","cs"))
for r in sorted(rows,key=lambda r:-r[1]): print("%-16s %12.3e %14.3e %16.3e %10.3g"%r)
