#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
sed -i 's/\r$//' _fix_mem.sh
scp -o StrictHostKeyChecking=no _fix_mem.sh root@162.211.183.120:/tmp/_fix.sh || exit 1
for i in $(seq 1 12); do
  if timeout 20 ssh -o StrictHostKeyChecking=no -o ConnectTimeout=6 root@162.211.183.120 'bash /tmp/_fix.sh' 2>&1 | tail -40; then :; fi
  echo "---attempt $i done---"
  break
done