#!/bin/bash
echo "== containers =="; docker ps -a --format '{{.Names}}|{{.Image}}|{{.Status}}'
echo "== volumes =="; docker volume ls
echo "== images (astrbot/napcat left?) =="; docker images | grep -iE "astrbot|napcat" || echo "(none)"
echo "== core depends_on / env =="
sed -n '2,40p' /opt/secretary-once/deploy/compose.yaml | grep -nE "depends_on|SECRETARY_ASTRBOT|SECRETARY_NAPCAT|image:|container_name"
echo "== freqtrade =="; docker ps --filter name=freqtrade --format '{{.Status}}'
docker logs --since 3m freqtrade 2>&1 | grep -c "Bot heartbeat"
echo "== resources =="; free -m | head -2; df -h / | tail -1
echo "== backup =="; du -sh /root/_removed_astrbot_napcat_20261128