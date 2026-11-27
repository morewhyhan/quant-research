L=/root/ft_userdata/user_data/logs/freqtrade_v26_dynamic_recovery_live.log
echo "=== force exit lines ==="
grep -a -i "force" $L | cut -c1-220 | head -20
echo "=== count ==="
grep -a -c -i "force" $L
echo "=== restarts ==="
grep -a -c "Starting freqtrade" $L
grep -a "Starting freqtrade" $L | cut -c1-140 | head -20
