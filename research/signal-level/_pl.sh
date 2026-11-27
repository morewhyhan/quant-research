
python3 -c "
import json
c=json.load(open('/root/ft_userdata/user_data/config.json'))
p=c['exchange']['pair_whitelist']
print(len(p))
open('/tmp/live_pairs.json','w').write(json.dumps(p))
print(p[:8])
"
