#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
sed -i 's/\r$//' _rm3.sh
scp -o StrictHostKeyChecking=no -o ConnectTimeout=10 _rm3.sh root@162.211.183.120:/tmp/_rm3.sh >/dev/null || exit 1
ssh -o StrictHostKeyChecking=no -o ConnectTimeout=10 root@162.211.183.120 'bash /tmp/_rm3.sh'