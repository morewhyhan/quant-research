#!/bin/bash
ssh -o StrictHostKeyChecking=no root@162.211.183.120 "python3 -c \"import json;c=json.load(open('/root/ft_userdata/user_data/config.json'));open('/tmp/live_pairs.txt','w').write('\\n'.join(c['exchange']['pair_whitelist']))\""
scp -q root@162.211.183.120:/tmp/live_pairs.txt /tmp/live_pairs.txt && wc -l /tmp/live_pairs.txt