#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
sed -i 's/\r$//' _final_chk.sh
scp -o StrictHostKeyChecking=no _final_chk.sh root@162.211.183.120:/tmp/_fc.sh >/dev/null || exit 1
ssh -o StrictHostKeyChecking=no root@162.211.183.120 'bash /tmp/_fc.sh'