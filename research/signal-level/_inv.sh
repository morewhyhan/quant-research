#!/bin/bash
echo "== all containers (name/image/compose project+dir) =="
docker ps -a --format '{{.Names}}|{{.Image}}|{{.Label "com.docker.compose.project"}}|{{.Label "com.docker.compose.project.working_dir"}}|{{.Status}}'
echo
echo "== networks =="
docker network ls
echo
echo "== volumes =="
docker volume ls
echo
echo "== images =="
docker images --format '{{.Repository}}:{{.Tag}}|{{.Size}}|{{.ID}}' | head -20
echo
echo "== compose files on disk =="
ls -d /root/*deploy* /root/*astrbot* /root/*napcat* /opt/*deploy* /opt/*astrbot* /opt/*napcat* 2>/dev/null
find /root /opt /srv -maxdepth 3 -name "docker-compose*.y*ml" -o -maxdepth 3 -name "compose*.y*ml" 2>/dev/null | head -20