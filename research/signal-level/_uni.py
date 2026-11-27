import json,os,glob
p="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/universes.json"
u=json.load(open(p))
print(type(u), list(u.keys())[:10] if isinstance(u,dict) else len(u))
for k in list(u.keys()):
    v=u[k]
    print(k, type(v), (len(v) if hasattr(v,'__len__') else v))
    if isinstance(v,list): print("  sample", v[:3])
    elif isinstance(v,dict): print("  keys", list(v)[:3], list(v.items())[:1])
