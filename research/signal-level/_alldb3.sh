set -e
U=/root/ft_userdata/user_data
rm -f /tmp/a1.sqlite* /tmp/a2.sqlite* /tmp/a3.sqlite*
cp $U/trades_e0v1e_v3_live.sqlite /tmp/a1.sqlite; cp $U/trades_e0v1e_v3_live.sqlite-wal /tmp/a1.sqlite-wal 2>/dev/null || true
cp $U/trades_f40scaled_live.sqlite /tmp/a2.sqlite; cp $U/trades_f40scaled_live.sqlite-wal /tmp/a2.sqlite-wal 2>/dev/null || true
cp $U/trades_kelly98_live.sqlite /tmp/a3.sqlite; cp $U/trades_kelly98_live.sqlite-wal /tmp/a3.sqlite-wal 2>/dev/null || true
docker exec freqtrade rm -f /tmp/a1.sqlite /tmp/a1.sqlite-wal /tmp/a2.sqlite /tmp/a2.sqlite-wal /tmp/a3.sqlite /tmp/a3.sqlite-wal || true
docker cp /tmp/a1.sqlite freqtrade:/tmp/a1.sqlite >/dev/null
docker cp /tmp/a1.sqlite-wal freqtrade:/tmp/a1.sqlite-wal >/dev/null 2>&1 || true
docker cp /tmp/a2.sqlite freqtrade:/tmp/a2.sqlite >/dev/null
docker cp /tmp/a2.sqlite-wal freqtrade:/tmp/a2.sqlite-wal >/dev/null 2>&1 || true
docker cp /tmp/a3.sqlite freqtrade:/tmp/a3.sqlite >/dev/null
docker cp /tmp/a3.sqlite-wal freqtrade:/tmp/a3.sqlite-wal >/dev/null 2>&1 || true
docker cp /tmp/_alldb3.py freqtrade:/tmp/_alldb3.py >/dev/null
docker exec freqtrade python /tmp/_alldb3.py
