echo "=== removals count ==="; docker logs --since 15m freqtrade 2>&1 | grep -c "in your blacklist"
echo "=== lines between 13:01:48 and 13:02:10 (non-traceback) ==="
docker logs --since 15m freqtrade 2>&1 | awk '/2026-11-27 13:01:49/,/2026-11-27 13:02:05/' | grep -vE "exchange_ws|^\s+File|^\s+\^|Traceback|raise |data = await|ohlcv = await|return await" | head -25
echo "=== whitelist now ==="
curl -s -u freqtrade:123 http://127.0.0.1:8080/api/v1/whitelist | head -c 400
echo
echo "=== api version/state ==="; curl -s -u freqtrade:123 http://127.0.0.1:8080/api/v1/show_config | python3 -c "import sys,json;d=json.load(sys.stdin);print({k:d[k] for k in ('state','max_open_trades','stake_amount','dry_run','timeframe') if k in d})"