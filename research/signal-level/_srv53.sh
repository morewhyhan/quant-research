docker exec freqtrade grep -rn "enable_ws" /freqtrade/freqtrade/exchange/*.py /freqtrade/freqtrade/exchange/**/*.py 2>/dev/null | head -10
echo "=== heartbeats / loop ==="
docker logs --since 8m freqtrade 2>&1 | grep -cE "Exception in continuously_async_watch_ohlcv"
docker logs --since 8m freqtrade 2>&1 | grep -E "Bot heartbeat| Analyzing|Long / Short|Entering|no entry" | tail -6