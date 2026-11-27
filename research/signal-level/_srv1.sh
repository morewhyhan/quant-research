set -e
echo "=== docker ps ==="
docker ps --format '{{.Names}}	{{.Image}}	{{.Status}}'
echo "=== my-strategies ==="
ls -la /root/ft_userdata/my-strategies/
echo "=== entrypoint ==="
cat /root/ft_userdata/user_data/entrypoint_ai_lstm.sh
echo "=== compose ==="
sed -n '1,60p' /root/ft_userdata/docker-compose.yml
echo "=== dbs ==="
ls -la /root/ft_userdata/user_data/*.sqlite 2>/dev/null
