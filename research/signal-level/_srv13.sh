L=/root/ft_userdata/user_data/logs/freqtrade_fixed200_live.log
echo "=== restart marker ==="; grep -n "Starting freqtrade" $L | tail -3
echo "=== lines after last restart ==="
START=$(grep -n "Starting freqtrade" $L | tail -1 | cut -d: -f1)
tail -n +$START $L > /tmp/last.log
wc -l /tmp/last.log
echo "=== errors in last run ==="; grep -cE "ERROR|Traceback" /tmp/last.log || true
grep -nE "ERROR" /tmp/last.log | head -5
echo "=== blacklist removals ==="; grep -c "in your blacklist" /tmp/last.log
echo "=== pairlist result ==="; grep -nE "Pairs passed|Whitelist|Futures pairs" /tmp/last.log | head -5
echo "=== subscribed pairs sample ==="; grep -o "VolumePairList - INFO - Pair [A-Z0-9]*/USDT" /tmp/last.log | head -3
echo "=== last 6 ==="; tail -6 /tmp/last.log