import json, pandas as pd
feat=pd.read_feather("/mnt/d/crypto-data/coin_feat.ft")
age={(r.coin,r.month):r.age_days for r in feat.itertuples()}
for i in range(1,13):
    m=f"2025-{i:02d}-01"
    src=f"/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_20025_M{i:02d}.json"
    d=json.load(open(src))
    wl=d["exchange"]["pair_whitelist"]
    for k in (100,150):
        c=json.loads(json.dumps(d)); c["exchange"]["pair_whitelist"]=wl[:k]
        json.dump(c,open(f"/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_w{k}_M{i:02d}.json","w"),indent=1)
    keep=[p for p in wl if age.get((p.split("/")[0],m),999)>=60]
    c=json.loads(json.dumps(d)); c["exchange"]["pair_whitelist"]=keep
    json.dump(c,open(f"/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_age60_M{i:02d}.json","w"),indent=1)
    print(f"M{i:02d} base {len(wl)} w100 100 w150 150 age60 {len(keep)}")
