import glob,os,json,pandas as pd
B="/mnt/c/Users/why/Desktop/ft_userdata"
vol=pd.read_csv("/mnt/d/crypto-data/bin_yearvol.csv").set_index("base")
STABLE={"USDC","FDUSD","TUSD","DAI","USDP","EUR","BUSD","USDD","PYUSD","USDE","USD1"}
def pairs(d):
    s=set()
    for f in glob.glob(f"{B}/user_data/data/{d}/futures/*-5m-futures.feather"):
        s.add(os.path.basename(f).replace("-5m-futures.feather","").replace("_USDT_USDT",""))
    return s
a25=pairs("okx_2025_full_server_archive"); a26=pairs("okx_2026_full")|pairs("okx_2026_tail")|pairs("okx_2026_combined")
def okxname(b,avail):
    if b in avail: return b
    if b.startswith("1000") and b[4:] in avail: return b[4:]
    return None
def build(col,avail,n=200):
    out=[];seen=set()
    for b in vol[col].dropna().sort_values(ascending=False).index:
        if b in STABLE or any(s in b for s in ["3L","3S","_UP","_DOWN"]): continue
        o=okxname(b,avail)
        if o and o not in seen:
            seen.add(o); out.append(o)
        if len(out)>=n: break
    return out
w25=build("v2024",a25); w26=build("v2025",a26)
# 需要下载的：2025 排名靠前但 2026 无数据
miss=[]
for b in vol["v2025"].dropna().sort_values(ascending=False).index[:260]:
    if b in STABLE: continue
    if okxname(b,a26) is None: miss.append(b)
miss=miss[:60]
print("w25",len(w25),"w26",len(w26),"miss",len(miss))
print("miss:",",".join(miss))
json.dump({"w25":w25,"w26":w26,"miss26":miss},open("/mnt/d/crypto-data/pools.json","w"))
