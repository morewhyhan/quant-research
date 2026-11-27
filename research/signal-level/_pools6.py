import pandas as pd,os,json,glob
B="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data"
vol=pd.read_csv("/mnt/d/crypto-data/bin_yearvol.csv").set_index("base")
STABLE={"USDC","FDUSD","TUSD","DAI","USDP","EUR","BUSD","USDD","PYUSD","USDE","USD1"}
def pairs(d):
    return {os.path.basename(f).replace("-5m-futures.feather","").replace("_USDT_USDT","")
            for f in glob.glob(f"{B}/{d}/futures/*-5m-futures.feather")}
a25=pairs("okx_2025_full_server_archive"); a26=pairs("okx_2026_union")
def build(col,avail,n=200):
    out=[]
    for b in vol[col].dropna().sort_values(ascending=False).index:
        b=str(b)
        if b in STABLE or any(s in b for s in ["3L","3S","_UP","_DOWN"]): continue
        o=b if b in avail else (b[4:] if b.startswith("1000") and b[4:] in avail else None)
        if o and o not in out: out.append(o)
        if len(out)>=n: break
    return out
P={"2025_nolook":build("v2024",a25),"2025_look":build("v2025",a25),
   "2026_nolook":build("v2025",a26),"2026_look":build("v2026",a26)}
for k,v in P.items(): print(k,len(v))
json.dump(P,open("/mnt/d/crypto-data/pools4.json","w"))
u=sorted(set(P["2026_nolook"])|set(P["2026_look"]))
json.dump(u,open("/mnt/d/crypto-data/u2026.json","w")); print("2026 union coins",len(u))
base=json.load(open('/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_2026_pool.json'))
out='/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/'
for k,v in P.items():
    c=json.loads(json.dumps(base)); c['strategy']='E0V1E_v3'; c['bot_name']='v3_'+k
    c['exchange']['pair_whitelist']=[f"{x}/USDT:USDT" for x in v]
    json.dump(c,open(out+f"cfg_v3_{k}.json","w"),indent=1)
print("ok")
