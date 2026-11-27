sleep 60
echo "=== ps ==="; docker ps --format '{{.Names}}	{{.Status}}' | grep freqtrade
echo "=== log ==="; tail -40 /root/ft_userdata/user_data/logs/freqtrade_fixed200_live.log 2>/dev/null || echo "(none)"
echo "=== grep warn ==="; grep -ciE "error|exception" /root/ft_userdata/user_data/logs/freqtrade_fixed200_live.log 2>/dev/null || true
