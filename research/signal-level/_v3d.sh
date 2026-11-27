set -e
docker cp /tmp/_v3d.py freqtrade:/tmp/_v3d.py >/dev/null
docker exec freqtrade python /tmp/_v3d.py
