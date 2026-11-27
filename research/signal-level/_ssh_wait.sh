set -u
for i in 1 2 3 4 5 6; do
  echo "try $i $(date -u +%H:%M:%S)"
  timeout 20 ssh -o StrictHostKeyChecking=no -o ConnectTimeout=12 -o PreferredAuthentications=publickey root@162.211.183.120 'echo ALIVE; uptime; uptime' 2>&1 | tail -4
  sleep 25
done