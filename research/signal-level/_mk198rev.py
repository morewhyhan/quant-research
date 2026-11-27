
import json
d=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_v3live198k.json"))
w=d["exchange"]["pair_whitelist"]
d["exchange"]["pair_whitelist"]=list(reversed(w))
json.dump(d,open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_v3live198rev.json","w"),indent=2)
print("ok",len(w),w[0],"->",w[-1])
