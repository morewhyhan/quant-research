curl -s -u freqtradder:123 http://127.0.0.1:8080/api/v1/whitelist > /tmp/w.json || true
curl -s -u freqtradder:123 -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8080/api/v1/whitelist
python3 - <<'PY'
import json,urllib.request,base64
req=urllib.request.Request("http://127.0.0.1:8080/api/v1/whitelist")
req.add_header("Authorization","Basic "+base64.b64encode(b"freqtrader:123").decode())
try:
    d=json.load(urllib.request.urlopen(req))
    w=d.get("whitelist",[])
    print("whitelist count:",len(w)); print(w[:8])
except Exception as e:
    print("ERR",e)
PY