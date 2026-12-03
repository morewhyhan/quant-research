#!/bin/bash
echo "--- dead containers ---"
docker ps -a --filter status=dead --format '{{.ID}}|{{.Names}}|{{.Status}}|{{.Image}}'
docker ps -a --filter status=created --format '{{.ID}}|{{.Names}}|{{.Image}}'
echo "--- inspect problem container ---"
for id in 55ad87f0cd36 5a5b9818853c; do echo "== $id =="; docker inspect -f '{{.Name}} {{.State.Status}} {{.Image}}' $id 2>&1 | head -2; done
echo "--- force remove ---"
timeout 40 docker rm -f 55ad87f0cd36 2>&1; echo rc=$?
timeout 40 docker rm -f 5a5b9818853c 2>&1; echo rc=$?
echo "--- volumes again ---"
for v in deploy_astrbot_data deploy_napcat_config deploy_napcat_plugins deploy_napcat_qq; do
  timeout 40 docker volume rm "$v" 2>&1; echo "rc=$? $v"
done
echo "--- final state ---"
docker ps -a --format '{{.Names}}|{{.Image}}|{{.Status}}'
docker volume ls
echo "--- compose validity ---"
python3 -c "import yaml,sys; [yaml.safe_load(open(p)) for p in ['/opt/secretary-once/deploy/compose.yaml','/opt/secretary-release-040c4ba/.dev/secretary-service/deploy/compose.yaml']]; print('yaml ok')" 2>&1 | tail -2
grep -nE "^  [a-z0-9_-]+:" /opt/secretary-once/deploy/compose.yaml | head -10
echo "--- freqtrade ---"; docker ps --filter name=freqtrade --format '{{.Status}}'