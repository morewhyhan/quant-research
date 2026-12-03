#!/bin/bash
python3 /tmp/_patch2.py
echo "--- services now ---"
grep -nE "^  [a-z0-9_-]+:" /opt/secretary-once/deploy/compose.yaml
echo "--- volumes section ---"
sed -n '60,80p' /opt/secretary-once/deploy/compose.yaml
echo "--- yaml check ---"
python3 -c "import yaml; d=yaml.safe_load(open('/opt/secretary-once/deploy/compose.yaml')); print('services:', list(d.get('services',{}))); print('volumes:', list(d.get('volumes',{}) or {}))"
echo "--- compose config ---"
cd /opt/secretary-once/deploy && timeout 60 docker compose config -q 2>&1 | tail -3; echo "config rc=$?"