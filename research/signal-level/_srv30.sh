sleep 90
docker logs --since 4m freqtrade 2>&1 | grep -m1 "Overriding exchange._ft_has"
python3 - <<'PY'
import json,urllib.request,base64
req=urllib.request.Request("http://127.0.0.1:8080/api/v1/whitelist")
req.add_header("Authorization","Basic "+base64.b64encode(b"freqtrader:123").decode())
d=json.load(urllib.request.urlopen(req)); w=d.get("whitelist",[])
print("count:",len(w)); print(w[:12])
PY