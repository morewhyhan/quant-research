docker images --format '{{.Repository}}:{{.Tag}}' | head -5
cp /tmp/_fixcfg.py /tmp/fixcfg.py 2>/dev/null || true
python3 /tmp/fixcfg.py
sleep 20; docker ps --format '{{.Names}} {{.Status}}' | grep freqtrade