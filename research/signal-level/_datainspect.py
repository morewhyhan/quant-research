import os,glob,json,re
import pandas as pd
D="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_combined/futures"
fs=sorted(os.listdir(D))
print("files",len(fs))
kinds={}
for f in fs:
    m=re.search(r"-(\d+[mhd])-futures\.feather$",f); k=m.group(1) if m else "?"
    kinds[k]=kinds.get(k,0)+1
print(kinds)
p5=[f for f in fs if "-5m-" in f]
print("5m pairs",len(p5),p5[:3])
cfg=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/live-replica/config.json"))
wl=cfg["exchange"]["pair_whitelist"]
have={"_".join(p.replace(":USDT","").split("/")) for p in wl}
names={f.split("-")[0] for f in p5}
print("wl",len(wl),"have",len(have&names),"missing",len(have-names))
s=pd.read_feather(f"{D}/{p5[0]}",columns=["date"])
print(p5[0], s.date.min(), s.date.max(), len(s))
import random
for f in random.sample(p5,4):
    s=pd.read_feather(f"{D}/{f}",columns=["date"])
    print(f, s.date.min().date(), s.date.max().date(), len(s))
