#!/bin/bash
ssh -o StrictHostKeyChecking=no -o ConnectTimeout=20 root@162.211.183.120 '
echo "=== containers"; docker ps --format "{{.Names}}	{{.Status}}	{{.Image}}"
echo "=== entrypoint"; tail -20 /root/ft_userdata/user_data/entrypoint_ai_lstm.sh 2>/dev/null
echo "=== db files"; ls -lt /root/ft_userdata/user_data/*.sqlite* 2>/dev/null | head -6
'