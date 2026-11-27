echo "=== backups ==="
ls -la /root/ft_userdata/user_data/*.bak.* 2>/dev/null | tail -8
echo "=== v3 dir ==="
ls -la /root/ft_userdata/my-strategies/E0V1E_v3 | head -20
echo "=== GATED dir ==="
ls -la /root/ft_userdata/my-strategies/E0V1E64_V26_GATED_DYNAMIC_RECOVERY_LIVE | head -20
echo "=== logs ==="
ls -lt /root/ft_userdata/user_data/logs | head -8
