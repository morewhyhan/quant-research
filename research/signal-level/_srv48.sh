echo "=== container ==="; docker ps --format '{{.Names}} {{.Status}}' | grep freqtrade
echo "=== strategy & state ==="
docker logs --since 3m freqtrade 2>&1 | grep -E "resolved strategy|Using resolved pairlist|Bot heartbeat|Processing|ERROR - |Stake per trade|Dry run is disabled" | head -12
echo "=== api ==="
python3 - <<'PY'
import json,urllib.request,base64
def get(p):
    r=urllib.request.Request("http://127.0.0.1:8080/api/v1/"+p)
    r.add_header("Authorization","Basic "+base64.b64encode(b"freqtrader:123").decode())
    return json.load(urllib.request.urlopen(r))
c=get("show_config"); print({k:c.get(k) for k in ("state","strategy","max_open_trades","stake_amount","dry_run","timeframe","trading_mode")})
b=get("balance"); print("balance:",b.get("total"),b.get("currencies")[:1])
s=get("status"); print("open trades:",len(s))
PY
echo "=== cron ==="; which crontab cron crond 2>/dev/null; systemctl is-active cron crond 2>/dev/null | head -2; date -u