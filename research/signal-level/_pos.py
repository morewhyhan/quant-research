import json
from freqtrade.configuration import Configuration
from freqtrade.exchange import Exchange
c=Configuration.from_files(["/freqtrade/user_data/config.json","/freqtrade/user_data/config.private.json"])
ex=Exchange(c)
p=ex.fetch_positions()
op=[x for x in p if float(x.get("contracts") or 0)!=0]
print("open positions:",len(op))
for x in op[:5]: print("  ",x["symbol"],x["side"],x.get("contracts"),x.get("unrealizedPnl"))
b=ex.get_balances()
print("balances total:", {k:v for k,v in (b.get("total") or {}).items() if v})
trades=ex.fetch_my_trades(limit=10)
print("last fills:")
for t in trades[-8:]:
    print("  ",t["datetime"],t["symbol"],t["side"],t["amount"],t["price"],t.get("fee"))
