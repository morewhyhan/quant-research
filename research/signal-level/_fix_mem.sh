#!/bin/bash
set -uo pipefail
echo "== before =="; free -m | head -3; uptime
if [ ! -f /swapfile ]; then
  echo "creating 4G swap..."
  fallocate -l 4G /swapfile || dd if=/dev/zero of=/swapfile bs=1M count=4096 status=none
  chmod 600 /swapfile
  mkswap /swapfile >/dev/null
  swapon /swapfile
  grep -q "/swapfile" /etc/fstab || echo "/swapfile none swap sw 0 0" >> /etc/fstab
  sysctl -w vm.swappiness=60 >/dev/null
  echo "swap on"
else
  swapon /swapfile 2>/dev/null; echo "swapfile existed"
fi
echo "== after swap =="; free -m | head -3
echo "== oom evidence =="
dmesg 2>/dev/null | grep -iE "out of memory|killed process|oom-kill" | tail -6 || echo "(none readable)"
echo "== container memory =="
docker stats --no-stream --format '{{.Name}}	{{.MemUsage}}	{{.CPUPerc}}' | head -8
echo "== freqtrade status =="
docker ps --filter name=freqtrade --format '{{.Status}}'
echo "== bot logs tail =="
docker logs --tail 8 freqtrade 2>&1 | tail -8