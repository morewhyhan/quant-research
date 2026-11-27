#!/bin/bash
for i in $(seq 1 24); do
  out=$(timeout 8 ssh -o StrictHostKeyChecking=no -o ConnectTimeout=5 root@162.211.183.120 'echo ALIVE; uptime; free -m | head -3; docker ps --format "{{.Names}} {{.Status}}"' 2>&1)
  if echo "$out" | grep -q ALIVE; then echo "UP at try $i"; echo "$out"; exit 0; fi
  echo "try $i: $(echo "$out" | tail -1)"
  sleep 10
done
echo NEVER