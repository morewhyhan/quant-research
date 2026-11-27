L=/root/ft_userdata/user_data/logs/freqtrade_v26_dynamic_recovery_live.log
echo "first/last:"; head -2 $L | cut -c1-80; tail -2 $L | cut -c1-80
echo "=== 2026-11-04 13:00-16:00 errors/warnings count ==="
awk '$1>="2026-11-04" && $2>="13:00:00" && $2<="16:00:00"' $L | wc -l
awk '$1=="2026-11-04" && $2>="13:00:00" && $2<="16:00:00"' $L | grep -a -c -i "error\|warning"
echo "=== sample ==="
awk '$1=="2026-11-04" && $2>="13:00:00" && $2<="16:00:00"' $L | grep -a -i "error\|warning" | cut -c1-160 | head -12
