import pandas as pd,os,glob
B="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data"
vol=pd.read_csv("/mnt/d/crypto-data/bin_yearvol.csv").set_index("base")
STABLE={"USDC","FDUSD","TUSD","DAI","USDP","EUR","BUSD","USDD","PYUSD","USDE","USD1"}
def pairs(d):
    return {os.path.basename(f).replace("-5m-futures.feather","").replace("_USDT_USDT","")
            for f in glob.glob(f"{B}/{d}/futures/*-5m-futures.feather")}
a26=pairs("okx_2026_union")
top=[]
for b in vol["v2026"].dropna().sort_values(ascending=False).index:
    b=str(b)
    if b in STABLE or any(s in b for s in ["3L","3S","_UP","_DOWN"]): continue
    top.append(b)
    if len(top)>=200: break
miss=[b for b in top if b not in a26 and not (b.startswith("1000") and b[4:] in a26)]
print("top200 2026:",len(top),"本地有:",len(top)-len(miss),"缺:",len(miss))
print(miss[:40])
open("/mnt/d/crypto-data/miss2026.txt","w").write("\n".join(miss))
