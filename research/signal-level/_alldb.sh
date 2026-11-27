set -e
rm -rf /tmp/dbs; mkdir -p /tmp/dbs
for f in /root/ft_userdata/user_data/trades_*.sqlite; do
  b=$(basename $f)
  cp $f /tmp/dbs/$b
  cp $f-wal /tmp/dbs/$b-wal 2>/dev/null || true
  cp $f-shm /tmp/dbs/$b-shm 2>/dev/null || true
done
ls -la /tmp/dbs
docker cp /tmp/dbs freqtrade:/tmp/dbs >/dev/null 2>&1 || true
docker exec freqtrade rm -rf /tmp/dbs; docker cp /tmp/dbs freqtrade:/tmp/dbs >/dev/null
docker cp /tmp/_alldb.py freqtrade:/tmp/_alldb.py >/dev/null
docker exec freqtrade python /tmp/_alldb.py
