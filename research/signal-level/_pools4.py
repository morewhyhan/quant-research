import pandas as pd,os,json,glob
B="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data"
vol=pd.read_csv("/mnt/d/crypto-data/bin_yearvol.csv").set_index("base")
STABLE={"USDC","FDUSD","TUSD","DAI","USDP","EUR","BUSD","USDD","PYUSD","USDE","USD1"}
def pairs(d):
    s=set()
    for f in glob.glob(f"{B}/{d}/futures/*-5m-futures.feather"):
        s.add(os.path.basename(f).replace("-5m-futures.feather","").replace("_USDT_USDT",""))
    return s
a25=pairs("okx_2025_full_server_archive")
a26=pairs("okx_2026_union")
print("avail 2025",len(a25),"2026 union",len(a26))
def build(col,avail,n=200):
    out=[]
    for b in vol[col].dropna().sort_values(ascending=False).index:
        b=str(b)
        if b in STABLE or any(s in b for s in ["3L","3S","_UP","_DOWN"]): continue
        o=b if b in avail else (b[4:] if b.startswith("1000") and b[4:] in avail else None)
        if o and o not in out: out.append(o)
        if len(out)>=n: break
    return out
P={}
P["2025_nolook"]=build("v2024",a25)
P["2025_look"]=build("v2025",a25)
P["2026_nolook"]=build("v2025",a26)
P["2026_look"]=build("v2026",a26)
for k,v in P.items(): print(k,len(v))
json.dump(P,open("/mnt/d/crypto-data/pools4.json","w"))
u=set()
for v in P.values(): u|=set(v)
print("union coins",len(u))
