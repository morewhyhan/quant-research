#!/bin/bash
sleep 90
echo "== tail =="; docker logs --tail 12 freqtrade 2>&1 | sed 's/^.*- //' | tail -12
echo "== heartbeats (10m) =="; docker logs --since 10m freqtrade 2>&1 | grep "Bot heartbeat" | tail -3
echo "== errors (10m, non-ws) =="; docker logs --since 10m freqtrade 2>&1 | grep -iE "error|exception" | grep -viE "websocket|watch_ohlcv|8443" | tail -5