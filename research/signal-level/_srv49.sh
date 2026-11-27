docker cp /tmp/_dbchk.py freqtrade:/tmp/_dbchk.py && docker exec freqtrade python3 /tmp/_dbchk.py
echo "=== exchange positions ==="
docker exec freqtrade python3 - <<'PY'
import json
from freqtrade.exchange import Exchange
from freqtrade.configuration import Configuration
c=Configuration.from_files(["/freqtrade/user_data/config.json","/freqtrade/user_data/config.private.json"]).get_config()
ex=Exchange(c)
p=ex.fetch_positions()
op=[x for x in p if float(x.get("contracts") or 0)!=0]
print("open positions:",len(op))
for x in op[:5]: print("  ",x["symbol"],x["side"],x.get("contracts"),x.get("unrealizedPnl"))
bal=ex.get_balances()
print("USDT free:",bal.get("total",{}).get("USDT") if isinstance(bal.get("total"),dict) else bal)
PY