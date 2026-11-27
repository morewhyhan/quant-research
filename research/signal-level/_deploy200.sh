set -e
TS=$(date +%Y%m%d_%H%M%S)
cd /root/ft_userdata
echo "[1] stop bot"
docker compose stop freqtrade || docker-compose stop freqtrade
echo "[2] archive old strategy dirs"
mkdir -p /root/ft_userdata/my-strategies/_archive_$TS
for d in /root/ft_userdata/my-strategies/E0V1E*; do
  [ -e "$d" ] && mv "$d" /root/ft_userdata/my-strategies/_archive_$TS/
done
echo "[3] install new strategy"
mkdir -p /root/ft_userdata/my-strategies/E0V1E64_V26_FIXED200_LIVE
tar xzf /tmp/fixed200.tgz -C /root/ft_userdata/my-strategies/E0V1E64_V26_FIXED200_LIVE
chmod -R a+r /root/ft_userdata/my-strategies/E0V1E64_V26_FIXED200_LIVE
ls /root/ft_userdata/my-strategies/E0V1E64_V26_FIXED200_LIVE | wc -l
echo "[4] entrypoint"
cp /root/ft_userdata/user_data/entrypoint_ai_lstm.sh /root/ft_userdata/user_data/entrypoint_ai_lstm.sh.bak.$TS
cat > /root/ft_userdata/user_data/entrypoint_ai_lstm.sh <<'EOF'
#!/bin/bash
set -e
echo "[entrypoint-fixed200] Starting E0V1E64_V26_FIXED200_LIVE (fixed 42 USDT = 20% of starting capital)"
exec freqtrade trade \
  --logfile /freqtrade/user_data/logs/freqtrade_fixed200_live.log \
  --db-url sqlite:////freqtrade/user_data/trades_fixed200_live.sqlite \
  --config /freqtrade/user_data/config.json \
  --config /freqtrade/user_data/config.private.json \
  --strategy E0V1E64_V26_FIXED200_LIVE \
  --strategy-path /freqtrade/my-strategies/E0V1E64_V26_FIXED200_LIVE
EOF
chmod +x /root/ft_userdata/user_data/entrypoint_ai_lstm.sh
echo "[5] pairlist -> VolumePairList 200 / 30d"
cp /root/ft_userdata/user_data/config.json /root/ft_userdata/user_data/config.json.bak.$TS
python3 - <<'PY'
import json
p='/root/ft_userdata/user_data/config.json'
c=json.load(open(p))
c['pairlists']=[{"method":"VolumePairList","number_assets":200,"sort_key":"quoteVolume",
                 "refresh_period":86400,"lookback_timeframe":"1d","lookback_period":30,
                 "min_value":1000000}]
json.dump(c,open(p,'w'),indent=2)
print("pairlists:",c['pairlists'])
PY
echo "[6] start bot"
docker compose up -d --force-recreate freqtrade || docker-compose up -d --force-recreate freqtrade
sleep 45
docker ps --format '{{.Names}}	{{.Status}}' | grep freqtrade
echo "[7] log"
tail -30 /root/ft_userdata/user_data/logs/freqtrade_fixed200_live.log 2>/dev/null || echo "no log yet"
echo "TS=$TS"
