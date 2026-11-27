docker exec freqtrade python3 /freqtrade/user_data/refresh_pool.py 2>&1 | tail -25
echo "=== restart ==="
cd /root/ft_userdata && docker compose restart freqtrade 2>&1 | tail -2
sleep 45
echo "=== whitelist ==="
python3 - <<'PY'
import json,urllib.request,base64
req=urllib.request.Request("http://127.0.0.1:8080/api/v1/whitelist")
req.add_header("Authorization","Basic "+base64.b64encode(b"freqtrader:123").decode())
d=json.load(urllib.request.urlopen(req)); w=d.get("whitelist",[])
print("count:",len(w)); print(w[:10])
PY