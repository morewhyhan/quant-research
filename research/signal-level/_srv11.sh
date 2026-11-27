set -e
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research
# refresh the two changed strategy files on the server
scp -o StrictHostKeyChecking=no strategies/e0v1e/v26-2x2/live-fixed200/E0V1E64_V26_FIXED200_LIVE.py root@162.211.183.120:/root/ft_userdata/my-strategies/E0V1E64_V26_FIXED200_LIVE/
scp -o StrictHostKeyChecking=no research/signal-level/_bl.py root@162.211.183.120:/tmp/_bl.py
ssh -o StrictHostKeyChecking=no root@162.211.183.120 "docker cp /tmp/_bl.py freqtrade:/tmp/_bl.py && docker exec freqtrade python3 /tmp/_bl.py"