set -e
ssh_dummy=1
docker cp /tmp/_lp1.py freqtrade:/tmp/_lp1.py >/dev/null
docker exec freqtrade python /tmp/_lp1.py
