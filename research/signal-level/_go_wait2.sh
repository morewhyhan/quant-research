#!/bin/bash
for i in $(seq 1 30); do
  if timeout 10 ssh -o StrictHostKeyChecking=no -o ConnectTimeout=6 root@162.211.183.120 'echo ALIVE; uptime' 2>/dev/null | grep -q ALIVE; then
    echo "UP after $((i*10))s"; timeout 10 ssh -o StrictHostKeyChecking=no root@162.211.183.120 'uptime; free -g | head -2'; exit 0
  fi
  sleep 10
done
echo "STILL REFUSED"