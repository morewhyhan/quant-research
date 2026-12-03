#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
sed -i 's/\r$//' _rm_bots.sh _patch_compose.py
scp -o StrictHostKeyChecking=no _rm_bots.sh root@162.211.183.120:/tmp/_rm.sh >/dev/null || exit 1
scp -o StrictHostKeyChecking=no _patch_compose.py root@162.211.183.120:/tmp/_patch.py >/dev/null || exit 1
ssh -o StrictHostKeyChecking=no root@162.211.183.120 'bash /tmp/_rm.sh'