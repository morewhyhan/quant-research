#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
sed -i 's/\r$//' _diag_after.sh
scp -o StrictHostKeyChecking=no _diag_after.sh root@162.211.183.120:/tmp/_da.sh >/dev/null || exit 1
ssh -o StrictHostKeyChecking=no root@162.211.183.120 'bash /tmp/_da.sh'