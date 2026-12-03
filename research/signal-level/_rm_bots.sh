#!/bin/bash
set -uo pipefail
TS=20261128
BK=/root/_removed_astrbot_napcat_$TS
mkdir -p $BK
echo "===== 1. backup ====="
tar czf $BK/deploy-compose-dirs.tar.gz /opt/secretary-once/deploy /opt/secretary-release-040c4ba/.dev/secretary-service/deploy 2>/dev/null
for v in deploy_astrbot_data deploy_napcat_config deploy_napcat_plugins deploy_napcat_qq; do
  tar czf $BK/$v.tar.gz -C /var/lib/docker/volumes/$v _data 2>/dev/null && echo "backed up $v"
done
du -sh $BK
echo "===== 2. stop & remove containers ====="
docker stop deploy-astrbot-1 deploy-napcat-1 2>&1 | tail -2
docker rm deploy-astrbot-1 deploy-napcat-1 2>&1 | tail -2
echo "===== 3. remove volumes ====="
docker volume rm deploy_astrbot_data deploy_napcat_config deploy_napcat_plugins deploy_napcat_qq 2>&1 | tail -4
echo "===== 4. remove images ====="
docker rmi soulter/astrbot:v4.29.1 mlikiowa/napcat-docker:latest 2>&1 | tail -2
echo "===== 5. patch compose files ====="
python3 /tmp/_patch.py
echo "===== 6. leftovers ====="
docker ps -a --format '{{.Names}}|{{.Image}}|{{.Status}}'
docker volume ls
echo "===== 7. result ====="
df -h / | tail -1; free -m | head -2
echo "===== 8. freqtrade still ok ====="
docker ps --filter name=freqtrade --format '{{.Status}}'
docker logs --tail 3 freqtrade 2>&1 | tail -3