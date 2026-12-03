#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
sed -i 's/\r$//' _hb.sh
scp -o StrictHostKeyChecking=no _hb.sh root@162.211.183.120:/tmp/_hb.sh >/dev/null || exit 1
ssh -o StrictHostKeyChecking=no root@162.211.183.120 'bash /tmp/_hb.sh'