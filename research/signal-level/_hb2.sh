#!/bin/bash
echo "== last log lines (no timestamp) =="
docker logs --tail 6 freqtrade 2>&1 | cut -c1-120
echo "== heartbeats in last 40 lines =="
docker logs --tail 40 freqtrade 2>&1 | grep -c "Bot heartbeat"
echo "== open trade =="
docker exec freqtrade curl -s -u freqtrader:123 http://127.0.0.1:8080/api/v1/status | head -c 300
echo
echo "== uptime/local time in container =="
docker exec freqtrade date -u