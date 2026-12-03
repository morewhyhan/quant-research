#!/bin/bash
echo "== status =="; docker ps --filter name=freqtrade --format '{{.Status}}'
echo "== heartbeats (last 5m) =="; docker logs --since 5m freqtrade 2>&1 | grep -c "Bot heartbeat"
echo "== ws exceptions (last 30m) =="; docker logs --since 30m freqtrade 2>&1 | grep -cE "Exception in continuously_async_watch_ohlcv"
echo "== open trade =="; docker exec freqtrade curl -s -u freqtrader:123 http://127.0.0.1:8080/api/v1/status | head -c 500; echo
echo "== mem =="; free -m | head -3
echo "== cron =="; crontab -l