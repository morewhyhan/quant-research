import glob,os,json,pandas as pd
B="/mnt/c/Users/why/Desktop/ft_userdata"
p=json.load(open("/mnt/d/crypto-data/pools.json")); w26=p["w26"]
def pairs(d):
    return {os.path.basename(f).replace("-5m-futures.feather","").replace("_USDT_USDT","") for f in glob.glob(f"{B}/user_data/data/{d}/futures/*-5m-futures.feather")}
A=pairs("okx_2026_full")|pairs("okx_2026_tail"); C=pairs("okx_12m_archive"); D=pairs("okx_2026_combined")
have=[b for b in w26 if b in A]
only12=[b for b in w26 if b not in A and b in C]
onlyc=[b for b in w26 if b not in A and b not in C and b in D]
none=[b for b in w26 if b not in A and b not in C and b not in D]
print("已有全年",len(have),"仅12m档",len(only12),"仅combined",len(onlyc),"全无",len(none))
print("仅12m:",",".join(only12))
print("仅combined:",",".join(onlyc))
print("全无:",",".join(none))
json.dump({"only12":only12,"onlyc":onlyc,"none":none},open("/mnt/d/crypto-data/cov26.json","w"))
