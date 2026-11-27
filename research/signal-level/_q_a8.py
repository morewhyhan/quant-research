import glob,os,json,pandas as pd
B="/mnt/c/Users/why/Desktop/ft_userdata"
vol=pd.read_csv("/mnt/d/crypto-data/bin_yearvol.csv").set_index("base")
STABLE={"USDC","FDUSD","TUSD","DAI","USDP","EUR","BUSD","USDD","PYUSD","USDE","USD1"}
def ok(b): return b not in STABLE and not any(s in b for s in ["3L","3S","UP_","DOWN_"]) and b.isascii()
def pairs(d):
    s=set()
    for f in glob.glob(f"{B}/user_data/data/{d}/futures/*-5m-futures.feather"):
        n=os.path.basename(f).replace("-5m-futures.feather","")
        s.add(n.replace("_USDT_USDT",""))
    return s
a25=pairs("okx_2025_full_server_archive")
a26=pairs("okx_2026_full")|pairs("okx_2026_tail")
r24=vol.v2024.dropna(); r25=vol.v2025.dropna()
t24=[b for b in r24.sort_values(ascending=False).index if ok(b)]
t25=[b for b in r25.sort_values(ascending=False).index if ok(b)]
w25=[b for b in t24 if b in a25][:200]
w26=[b for b in t25 if b in a26][:200]
miss26=[b for b in t25 if b not in a26][:60]
print("2025池(2024排名 ∩ OKX2025数据):",len(w25)," 缺(不在OKX池):",len([b for b in t24[:200] if b not in a25]))
print("2026池(2025排名 ∩ 现有2026数据):",len(w26)," 需下载:",len(miss26))
print("2026需下载:",",".join(miss26))
json.dump({"w25":w25,"w26":w26,"miss26":miss26},open("/mnt/d/crypto-data/pools.json","w"))
print("w25前10",w25[:10])
print("w26前10",w26[:10])
