#!/bin/bash
# 每周重排前 200 币池并重启生效；失败则保留旧池、不重启。
# 部署位置：/root/ft_userdata/weekly_pool.sh（见部署手册第 9 节）
set -uo pipefail
LOG=/root/ft_userdata/user_data/logs/pool_refresh.log
TS=$(date -u +%Y-%m-%dT%H:%M:%SZ)
echo "=== $TS start" >> "$LOG"
cp /root/ft_userdata/user_data/config.json /root/ft_userdata/user_data/config.json.weekbak

docker exec freqtrade python3 /freqtrade/user_data/refresh_pool.py >> "$LOG" 2>&1
RC=$?
echo "refresh rc=$RC" >> "$LOG"
if [ "$RC" -ne 0 ]; then
  echo "ABORT: refresh failed, keeping old pool, no restart" >> "$LOG"
  cp /root/ft_userdata/user_data/config.json.weekbak /root/ft_userdata/user_data/config.json
  exit 1
fi

cd /root/ft_userdata && docker compose restart freqtrade >> "$LOG" 2>&1
sleep 60
echo "--- whitelist after restart ---" >> "$LOG"
docker exec freqtrade curl -s -u freqtrader:123 http://127.0.0.1:8080/api/v1/whitelist >> "$LOG" 2>&1
echo "=== $TS done" >> "$LOG"
