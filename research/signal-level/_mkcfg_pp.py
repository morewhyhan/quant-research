import json,os
cfgdir="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
sp="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/strategies/e0v1e/v26-2x2"
j=json.load(open(os.path.join(sp,"E0V1E64_V26_F40_FINAL.json")))
j["strategy_name"]="E0V1E64_V26_F40_PROP20"
json.dump(j,open(os.path.join(sp,"E0V1E64_V26_F40_PROP20.json"),"w"),indent=1)
for k in [f"M{i:02d}" for i in range(1,13)]:
    c=json.load(open(os.path.join(cfgdir,f"cfg_v3m25_{k}.json"))); c["strategy"]="E0V1E64_V26_F40_PROP20"
    json.dump(c,open(os.path.join(cfgdir,f"cfg_pp25_{k}.json"),"w"),indent=1)
for k in [f"M{i:02d}" for i in range(1,12)]:
    c=json.load(open(os.path.join(cfgdir,f"cfg_v3m26_{k}.json"))); c["strategy"]="E0V1E64_V26_F40_PROP20"
    json.dump(c,open(os.path.join(cfgdir,f"cfg_pp26_{k}.json"),"w"),indent=1)
print("ok")