
import json,os,glob
w=json.load(open("/tmp/w198.json"))
have=set(os.path.basename(p).replace("_USDT_USDT","") for p in glob.glob("/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_full/futures/*_USDT_USDT-5m-futures.feather"))
miss=[p for p in w if p.split("/")[0] not in have]
print("198 list, missing data:", len(miss))
print([m.split("/")[0] for m in miss])
