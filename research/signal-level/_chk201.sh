sleep 45
L=/root/ft_userdata/user_data/logs/freqtrade_fixed200_live.log
echo "=== resolved/first lines ==="; grep -nE "resolved strategy|Strategy using|migrate|Loading" $L | head -10
echo "=== whitelist size ==="; grep -c "in your blacklist" $L; grep -nE "Whitelist with|pairs" $L | tail -5
echo "=== errors ==="; grep -nE "ERROR|Traceback|Exception" $L | head -20
echo "=== tail ==="; tail -6 $L
echo "=== docker ==="; docker ps --format '{{.Names}}	{{.Status}}' | grep freqtrade