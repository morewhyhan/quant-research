set -e
D=/root/ft_userdata/user_data/trades_f40scaled_live.sqlite
rm -f /tmp/lp.sqlite*
cp $D /tmp/lp.sqlite
cp $D-wal /tmp/lp.sqlite-wal 2>/dev/null || true
cp $D-shm /tmp/lp.sqlite-shm 2>/dev/null || true
docker cp /tmp/lp.sqlite freqtrade:/tmp/lp.sqlite >/dev/null
docker cp /tmp/lp.sqlite-wal freqtrade:/tmp/lp.sqlite-wal >/dev/null 2>&1 || true
docker cp /tmp/lp.sqlite-shm freqtrade:/tmp/lp.sqlite-shm >/dev/null 2>&1 || true
docker cp /tmp/_lp.py freqtrade:/tmp/_lp.py >/dev/null
docker exec freqtrade python /tmp/_lp.py
