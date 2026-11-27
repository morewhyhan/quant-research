
import json,os,glob
p="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/"
d=json.load(open(p+"cfg_2026_prior.json"))
w=d["exchange"]["pair_whitelist"]
print("cfg_2026_prior:",len(w),"wallet",d.get("dry_run_wallet"),"mot",d["max_open_trades"],"pairs0",w[:3])
dirs=["okx_2026_full","okx_2026_combined","okx_2026_tail","okx_2025_full_server_archive"]
for dd in dirs:
    base="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/"+dd+"/futures"
    if not os.path.isdir(base): print(dd,"MISSING"); continue
    have=set(os.path.basename(f).split("-")[0].replace("_USDT_USDT","") for f in glob.glob(base+"/*-5m-futures.feather"))
    cov=sum(1 for x in w if x.split("/")[0] in have)
    print(dd,"files",len(have),"cover",cov,"/",len(w))
