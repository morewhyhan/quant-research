import json,os
base='/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/'
pools=json.load(open('/mnt/d/crypto-data/pools.json')) if os.path.exists('/mnt/d/crypto-data/pools.json') else None
print(type(pools), list(pools.keys())[:5] if isinstance(pools,dict) else len(pools))
for k in list(pools.keys())[:5] if isinstance(pools,dict) else []:
    v=pools[k]; print(k, type(v), (len(v) if hasattr(v,'__len__') else v), (v[:5] if isinstance(v,list) else v))
