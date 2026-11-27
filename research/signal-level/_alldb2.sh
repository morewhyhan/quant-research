set -e
docker exec freqtrade rm -rf /tmp/dbs || true
docker cp /tmp/dbs freqtrade:/tmp/dbs2 >/dev/null
docker cp /tmp/_alldb.py freqtrade:/tmp/_alldb.py >/dev/null
docker exec freqtrade sed -i "s#/tmp/dbs/#/tmp/dbs2/#" /tmp/_alldb.py
docker exec freqtrade python /tmp/_alldb.py
