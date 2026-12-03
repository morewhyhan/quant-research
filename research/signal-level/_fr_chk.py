import json, glob
P=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/month_pools.json"))
print(type(P), list(P)[:3])
k=list(P)[0]; print(k, P[k][:5], len(P[k]))
print("dirs fx200:", sorted(glob.glob("/mnt/d/crypto-data/bt_fx200/*"))[:6])
print("dirs okxpool:", sorted(glob.glob("/mnt/d/crypto-data/bt_okxpool_bin/*"))[:4])
