import os,json
import pandas as pd
D="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_combined/futures"
cfg=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/live-replica/config.json"))
wl=cfg["exchange"]["pair_whitelist"]
def fn(p):
    b=p.split("/")[0]; return f"{b}_USDT_USDT-5m-futures.feather"
miss=[p for p in wl if not os.path.exists(f"{D}/{fn(p)}")]
print("wl",len(wl),"missing",len(miss),miss[:10])
empty=[]
for p in wl:
    f=f"{D}/{fn(p)}"
    if os.path.exists(f):
        try:
            s=pd.read_feather(f,columns=["date"])
            if len(s)==0: empty.append(p)
        except Exception as e: empty.append(p)
print("empty",len(empty),empty[:10])
