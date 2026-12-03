#!/bin/bash
echo "--- rm containers ---"
timeout 60 docker rm -f deploy-astrbot-1 2>&1; echo "rc=$?"
timeout 60 docker rm -f deploy-napcat-1 2>&1; echo "rc=$?"
echo "--- rm volumes ---"
for v in deploy_astrbot_data deploy_napcat_config deploy_napcat_plugins deploy_napcat_qq; do
  timeout 60 docker volume rm "$v" 2>&1; echo "rc=$? $v"
done
echo "--- rm images ---"
timeout 90 docker rmi soulter/astrbot:v4.29.1 2>&1 | tail -2
timeout 90 docker rmi mlikiowa/napcat-docker:latest 2>&1 | tail -2
echo "--- patch compose ---"
timeout 30 python3 /tmp/_patch.py 2>&1
echo "--- state ---"
docker ps -a --format '{{.Names}}|{{.Image}}|{{.Status}}'
docker volume ls
echo "--- freqtrade ---"
docker ps --filter name=freqtrade --format '{{.Status}}'
free -m | head -2; df -h / | tail -1