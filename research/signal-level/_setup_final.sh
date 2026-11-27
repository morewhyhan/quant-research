#!/bin/bash
set -uo pipefail
echo "== swap / oom history =="
swapon --show || echo "(no swap)"
dmesg 2>/dev/null | grep -iE "out of memory|killed process" | tail -5 || echo "(dmesg not readable)"
journalctl -k --since "2 days ago" 2>/dev/null | grep -iE "Out of memory|Killed process" | tail -5 || true

echo "== install weekly script =="
cp /tmp/weekly_pool.sh /root/ft_userdata/weekly_pool.sh
chmod +x /root/ft_userdata/weekly_pool.sh
sed -i 's/\r$//' /root/ft_userdata/weekly_pool.sh
( crontab -l 2>/dev/null | grep -v weekly_pool.sh
  echo "20 1 * * 1 /bin/bash /root/ft_userdata/weekly_pool.sh >> /root/ft_userdata/user_data/logs/pool_refresh.log 2>&1" ) | crontab -
echo "--- crontab ---"; crontab -l
echo "--- cron service ---"; systemctl is-active cron || service cron status | head -3

echo "== deploy strategy file =="
cp /tmp/E0V1E64_V26_FIXED200_LIVE.py /root/ft_userdata/my-strategies/E0V1E64_V26_FIXED200_LIVE/
grep -n "stake_floor" /root/ft_userdata/my-strategies/E0V1E64_V26_FIXED200_LIVE/E0V1E64_V26_FIXED200_LIVE.py | head -3

echo "== restart bot =="
cd /root/ft_userdata && docker compose restart freqtrade >/dev/null 2>&1
sleep 75
echo "== verify params (35.9 0.0 0.6 0.0) =="
docker exec freqtrade python3 -c "
import sys; sys.path.insert(0,'/freqtrade/my-strategies/E0V1E64_V26_FIXED200_LIVE')
from E0V1E64_V26_FIXED200_LIVE import E0V1E64_V26_FIXED200_LIVE as S
print(S.stake_floor, S.stake_fraction, S.stake_cap_ratio, S.stake_guard_multiple)"
echo "== api show =="
docker exec freqtrade curl -s -u freqtrader:123 http://127.0.0.1:8080/api/v1/show | head -c 260; echo
echo "== whitelist =="
docker exec freqtrade curl -s -u freqtrader:123 http://127.0.0.1:8080/api/v1/whitelist | head -c 260; echo
echo "== open trades =="
docker exec freqtrade curl -s -u freqtrader:123 http://127.0.0.1:8080/api/v1/status | head -c 300; echo
echo "== mem now =="
free -m | head -3
docker stats --no-stream --format '{{.Name}} {{.MemUsage}} {{.CPUPerc}}' | head -6