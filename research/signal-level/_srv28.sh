cd /root/ft_userdata && docker compose restart freqtrade >/dev/null 2>&1
sleep 5
scp -o StrictHostKeyChecking=no /tmp/_cfgvol.py root@162.211.183.120:/tmp/x.py 2>/dev/null || true