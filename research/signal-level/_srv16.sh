echo "=== container ==="; docker inspect -f '{{.State.StartedAt}} {{.State.Status}}' freqtrade
echo "=== stdout last 5m: blacklist count ==="; docker logs --since 6m freqtrade 2>&1 | grep -c "in your blacklist" || true
echo "=== stdout last 5m: sample ==="; docker logs --since 6m freqtrade 2>&1 | grep -E "VolumePairList|Whitelist|ERROR" | tail -8
echo "=== stdout start ==="; docker logs --since 6m freqtrade 2>&1 | head -12