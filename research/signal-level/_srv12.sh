set -e
cd /root/ft_userdata
echo "=== private cfg keys ==="
python3 -c "import json;d=json.load(open('/root/ft_userdata/user_data/config.private.json'));print({k:(list(v)[:5] if isinstance(v,dict) else v) for k,v in d.items()})"
echo "=== restart ==="
docker compose up -d --force-recreate freqtrade >/dev/null 2>&1 || docker-compose up -d --force-recreate freqtrade >/dev/null 2>&1
sleep 75
L=/root/ft_userdata/user_data/logs/freqtrade_fixed200_live.log
echo "=== errors ==="; grep -cE "ERROR|Traceback" $L || true
grep -nE "ERROR" $L | head -5
echo "=== resolved ==="; grep -nE "resolved strategy|Strategy using|Dry run is|Using pairlist|Whitelist with" $L | head -8
echo "=== tail ==="; tail -4 $L
docker ps --format '{{.Names}}	{{.Status}}' | grep freqtrade