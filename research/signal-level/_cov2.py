
import json,glob,os
w=json.load(open("/tmp/w198.json"))
have=set()
for p in glob.glob("/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_full/futures/*-5m-futures.feather"):
    have.add(os.path.basename(p).split("-")[0].replace("_USDT_USDT",""))
miss=[p.split("/")[0] for p in w if p.split("/")[0] not in have]
print(len(have),"have;",len(w),"list; missing",len(miss))
print(miss)
