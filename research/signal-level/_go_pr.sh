#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
sed -i 's/\r$//' _post_reboot.sh
scp -o StrictHostKeyChecking=no _post_reboot.sh root@162.211.183.120:/tmp/_pr.sh || exit 1
ssh -o StrictHostKeyChecking=no root@162.211.183.120 'bash /tmp/_pr.sh'