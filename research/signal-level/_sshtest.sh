#!/bin/bash
timeout 30 ssh -o BatchMode=yes -o StrictHostKeyChecking=no root@162.211.183.120 'date -u; docker ps --format "{{.Names}} {{.Status}}"; ls -la /root/ft_userdata/user_data/*.sqlite'
