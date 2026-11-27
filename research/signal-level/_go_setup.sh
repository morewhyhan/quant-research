#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research
sed -i 's/\r$//' research/signal-level/_setup_final.sh strategies/e0v1e/v26-2x2/live-fixed200/E0V1E64_V26_FIXED200_LIVE.py strategies/e0v1e/v26-2x2/live-fixed200/weekly_pool.sh
scp -o StrictHostKeyChecking=no research/signal-level/_setup_final.sh root@162.211.183.120:/tmp/_setup.sh || exit 1
scp -o StrictHostKeyChecking=no strategies/e0v1e/v26-2x2/live-fixed200/E0V1E64_V26_FIXED200_LIVE.py root@162.211.183.120:/tmp/ || exit 1
scp -o StrictHostKeyChecking=no strategies/e0v1e/v26-2x2/live-fixed200/weekly_pool.sh root@162.211.183.120:/tmp/ || exit 1
ssh -o StrictHostKeyChecking=no root@162.211.183.120 'bash /tmp/_setup.sh'