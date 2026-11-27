#!/bin/bash
set -e
cd /tmp
rm -f f40.sqlite* v3.sqlite*
timeout 60 ssh -o BatchMode=yes root@162.211.183.120 "ls -la /root/ft_userdata/user_data/*.sqlite*"
for f in trades_f40scaled_live trades_e0v1e_v3_live; do
  timeout 60 ssh -o BatchMode=yes root@162.211.183.120 "cp /root/ft_userdata/user_data/$f.sqlite /tmp/$f.sqlite; [ -f /root/ft_userdata/user_data/$f.sqlite-wal ] && cp /root/ft_userdata/user_data/$f.sqlite-wal /tmp/$f.sqlite-wal; true"
  timeout 90 scp -q -o BatchMode=yes root@162.211.183.120:/tmp/$f.sqlite* /tmp/ || echo "scp fail $f"
done
ls -la /tmp/*.sqlite* 2>/dev/null
