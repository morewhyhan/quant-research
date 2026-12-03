#!/bin/bash
echo "===== /opt/secretary-once/deploy/compose.yaml (services) ====="
grep -nE "^  [a-z0-9_-]+:|image:|container_name:|volumes:|- \./|ports:|networks:" /opt/secretary-once/deploy/compose.yaml | head -60
echo
echo "===== napcat compose ====="
grep -nE "^  [a-z0-9_-]+:|image:|container_name:|volumes:|- \./|ports:|networks:" /opt/secretary-release-040c4ba/.dev/secretary-service/deploy/compose.yaml | head -60
echo
echo "===== references to astrbot/napcat in system configs ====="
grep -rl -iE "astrbot|napcat" /etc/systemd/system /etc/cron* /etc/nginx /root/*.sh /root/*.yml /root/*.yaml 2>/dev/null | head -20
echo "--- crontab ---"; crontab -l 2>/dev/null | grep -iE "astrbot|napcat" || echo "(none)"
echo "--- systemd units ---"; systemctl list-units --all 2>/dev/null | grep -iE "astrbot|napcat" || echo "(none)"
echo
echo "===== volumes size ====="
du -sh /var/lib/docker/volumes/deploy_astrbot_data /var/lib/docker/volumes/deploy_napcat_* 2>/dev/null
echo "===== disk before ====="; df -h / | tail -1; free -m | head -2