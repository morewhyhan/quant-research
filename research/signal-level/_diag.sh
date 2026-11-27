#!/bin/bash
ssh -o StrictHostKeyChecking=no root@162.211.183.120 "
echo '=== manifest'; cat /root/ft_userdata/my-strategies/E0V1E64_V26_F40SCALED_LIVE/DEPLOYMENT_MANIFEST.txt
echo '=== file mtimes'; ls -l --time-style=full-iso /root/ft_userdata/my-strategies/E0V1E64_V26_F40SCALED_LIVE/*.py | awk '{print $6, $7, $9}'
echo '=== container start'; docker inspect -f '{{.State.StartedAt}}' freqtrade
echo '=== private config keys'; python3 -c "
import json;c=json.load(open('/root/ft_userdata/user_data/config.private.json'))
print(list(c.keys()))
print('pairlist override:', 'pair_whitelist' in c.get('exchange',{}), len(c.get('exchange',{}).get('pair_whitelist',[])))
print('strategy', c.get('strategy'))
print('trading_mode', c.get('trading_mode'), c.get('margin_mode'))
print('timeframe', c.get('timeframe'))
print('protections', c.get('protections'))
print('order_types', c.get('order_types'))
"
"