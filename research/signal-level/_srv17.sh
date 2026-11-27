sleep 40
echo "=== api ping ==="; curl -s -u freqtrade:123 http://127.0.0.1:8080/api/v1/ping
echo
echo "=== whitelist ==="
curl -s -u freqtrade:123 http://127.0.0.1:8080/api/v1/whitelist | python3 -c "
import sys,json
d=json.load(sys.stdin); w=d.get('whitelist',[])
print('count',len(w)); print(w[:10])
bad=[p for p in w if p.split('/')[0] in ('SAMSUNG','TQQQ','SQQQ','UVXY','NVDA','TSLA','SPY','QQQ')]
print('stocks still in list:',bad)
"
echo "=== errors last 3m ==="; docker logs --since 3m freqtrade 2>&1 | grep -cE "ERROR"
docker logs --since 3m freqtrade 2>&1 | grep -E "ERROR" | grep -v exchange_ws | head -5