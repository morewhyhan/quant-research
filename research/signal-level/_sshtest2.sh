#!/bin/bash
echo "== docker"
timeout 30 ssh -o BatchMode=yes root@162.211.183.120 "docker ps 2>&1 | head -5"
echo "== ls"
timeout 30 ssh -o BatchMode=yes root@162.211.183.120 "ls -la /root/ft_userdata/user_data/ 2>&1 | head -20"
