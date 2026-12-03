#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
sed -i 's/\r$//' _chk_rm.sh
scp -o StrictHostKeyChecking=no -o ConnectTimeout=10 _chk_rm.sh root@162.211.183.120:/tmp/_cr.sh >/dev/null || exit 1
ssh -o StrictHostKeyChecking=no -o ConnectTimeout=10 root@162.211.183.120 'timeout 60 bash /tmp/_cr.sh'