#!/bin/bash
# 每小时重试 60 次（每次间隔 60s），成功即退出
for i in $(seq 1 60); do
  out=$(timeout 15 ssh -o StrictHostKeyChecking=no -o ConnectTimeout=10 -o PreferredAuthentications=publickey root@162.211.183.120 'echo ALIVE; uptime' 2>&1)
  if echo "$out" | grep -q ALIVE; then
    echo "BACK at try $i $(date -u +%H:%M:%S)"; echo "$out"; exit 0
  fi
  sleep 60
done
echo "STILL DOWN after 60 tries"