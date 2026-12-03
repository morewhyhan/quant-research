#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
sed -i 's/\r$//' _rm4.sh _patch2.py
scp -o StrictHostKeyChecking=no _rm4.sh root@162.211.183.120:/tmp/_rm4.sh >/dev/null || exit 1
scp -o StrictHostKeyChecking=no _patch2.py root@162.211.183.120:/tmp/_patch2.py >/dev/null || exit 1
ssh -o StrictHostKeyChecking=no root@162.211.183.120 'bash /tmp/_rm4.sh'