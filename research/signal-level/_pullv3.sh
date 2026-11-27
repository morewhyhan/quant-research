set -e
scp -o StrictHostKeyChecking=no root@162.211.183.120:/root/ft_userdata/user_data/trades_e0v1e_v3_live.sqlite /tmp/v3.sqlite
scp -o StrictHostKeyChecking=no root@162.211.183.120:/root/ft_userdata/user_data/trades_e0v1e_v3_live.sqlite-wal /tmp/v3.sqlite-wal || true
ls -la /tmp/v3.sqlite*
