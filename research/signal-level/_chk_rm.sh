#!/bin/bash
echo "== docker ps =="; docker ps -a --format '{{.Names}}|{{.Image}}|{{.Status}}'
echo "== volumes =="; docker volume ls
echo "== backup dir =="; ls -la /root/_removed_astrbot_napcat_20261128 2>/dev/null | head
echo "== disk/mem =="; df -h / | tail -1; free -m | head -2