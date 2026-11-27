#!/bin/bash
ssh -o StrictHostKeyChecking=no root@162.211.183.120 "python3 - <<'EOF'
import json
c=json.load(open('/root/ft_userdata/user_data/config.json'))
print('exchange pairs', len(c.get('exchange',{}).get('pair_whitelist',[])))
pl=c.get('pairlists',[])
print('pairlists', [p.get('method') for p in pl])
for p in pl:
    if p.get('method')=='StaticPairList':
        print('static n', len(p.get('pairs',[])))
    if p.get('method')=='VolumePairList':
        print('vol', {k:v for k,v in p.items() if k!='method'})
print('max_open_trades', c.get('max_open_trades'))
print('timeframe', c.get('timeframe'))
EOF"