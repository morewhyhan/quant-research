echo "== my-strategies"
ls -1 /root/ft_userdata/my-strategies/ 2>/dev/null
echo "== dbs"
ls -la /root/ft_userdata/user_data/*.sqlite 2>/dev/null | awk '{print $5, $9}'
echo "== entrypoint"
cat /root/ft_userdata/user_data/entrypoint_ai_lstm.sh 2>/dev/null | tail -20
echo "== running"
ps aux | grep -o 'strategy [A-Za-z0-9_]*' | head -5