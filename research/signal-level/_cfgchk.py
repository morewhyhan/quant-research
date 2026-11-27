import json
c=json.load(open('/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_2026_pool.json'))
print({k:(v if not isinstance(v,(dict,list)) else type(v).__name__) for k,v in c.items()})
print('exchange keys',list(c['exchange'].keys()))
print('datadir',c.get('datadir'),'timerange',c.get('timerange'),'strategy',c.get('strategy'))
