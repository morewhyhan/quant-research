import json, os
P="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
binp=json.load(open("/mnt/d/crypto-data/bin_pools_2025.json"))["pools"]
BN="/mnt/d/crypto-data/binance-um-5m/futures"
avail={f[:-len("_USDT_USDT-5m-futures.feather")] for f in os.listdir(BN) if f.endswith(".feather")}
for m in range(1,13):
    k=f"2025{m:02d}"; mm=f"{m:02d}"
    okx=[p.split("/")[0] for p in json.load(open(f"{P}/cfg_20025_M{mm}.json"))["exchange"]["pair_whitelist"]]
    bn=binp[k]
    both=[c for c in okx if c in avail]
    inter=set(okx)&set(bn)
    print(k, "okx", len(okx), "okx_avail_bn", len(both), "bn", len(bn),
          "overlap", len(inter), "jaccard %.2f"%(len(inter)/len(set(okx)|set(bn))),
          "okx_only", len(set(okx)-set(bn)), "bn_only", len(set(bn)-set(okx)))
