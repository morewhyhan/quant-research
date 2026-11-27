import pandas as pd,os,json,glob
B="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data"
vol=pd.read_csv("/mnt/d/crypto-data/bin_yearvol.csv").set_index("base")
STABLE={"USDC","FDUSD","TUSD","DAI","USDP","EUR","BUSD","USDD","PYUSD","USDE","USD1"}
a25={os.path.basename(f).replace("-5m-futures.feather","").replace("_USDT_USDT","")
     for f in glob.glob(f"{B}/okx_2025_full_server_archive/futures/*-5m-futures.feather")}
out=[]
for b in vol["v2025"].dropna().sort_values(ascending=False).index:
    b=str(b)
    if b in STABLE or any(s in b for s in ["3L","3S","_UP","_DOWN"]): continue
    o=b if b in a25 else (b[4:] if b.startswith("1000") and b[4:] in a25 else None)
    if o and o not in out: out.append(o)
    if len(out)>=136: break
print("look136",len(out))
base=json.load(open('/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_2026_pool.json'))
base['strategy']='E0V1E_v3'; base['bot_name']='v3_2025_look136'
base['exchange']['pair_whitelist']=[f"{x}/USDT:USDT" for x in out]
json.dump(base,open('/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_v3_2025_look136.json','w'),indent=1)
