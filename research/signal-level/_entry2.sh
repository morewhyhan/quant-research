set -e
echo "=== entrypoint ==="
cat /root/ft_userdata/user_data/entrypoint_ai_lstm.sh
echo "=== strategy dirs ==="
docker exec freqtrade bash -lc 'ls -la /freqtrade/user_data/strategies 2>/dev/null | head -20; echo ---; ls /freqtrade/my-strategies 2>/dev/null | head; echo ---; ls /freqtrade/user_data/my-strategies 2>/dev/null | head'
