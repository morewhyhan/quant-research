
ls -la /root/ft_userdata/my-strategies/ 2>/dev/null
echo "=== live dir ==="
find /root/ft_userdata/my-strategies -maxdepth 3 -name "*.py" | head -40
echo "=== entrypoint ==="
cat /root/ft_userdata/user_data/entrypoint_ai_lstm.sh 2>/dev/null
