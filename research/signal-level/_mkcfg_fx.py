import json,glob,os,copy
cfgdir="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
tpl=json.load(open(os.path.join(cfgdir,"E0V1E64_V26_F40_FINAL.json"))) if os.path.exists(os.path.join(cfgdir,"E0V1E64_V26_F40_FINAL.json")) else None
base=json.load(open(os.path.join(cfgdir,"cfg_v3m25_M01.json")))
j=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/strategies/e0v1e/v26-2x2/E0V1E64_V26_F40_FINAL.json"))
j["strategy_name"]="E0V1E64_V26_F40_FIXED400"
json.dump(j,open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/strategies/e0v1e/v26-2x2/E0V1E64_V26_F40_FIXED400.json","w"),indent=1)
n=0
for k in [f"M{i:02d}" for i in range(1,13)]:
    c=json.load(open(os.path.join(cfgdir,f"cfg_v3m25_{k}.json"))); c["strategy"]="E0V1E64_V26_F40_FIXED400"
    json.dump(c,open(os.path.join(cfgdir,f"cfg_fx25_{k}.json"),"w"),indent=1); n+=1
for k in [f"M{i:02d}" for i in range(1,12)]:
    c=json.load(open(os.path.join(cfgdir,f"cfg_v3m26_{k}.json"))); c["strategy"]="E0V1E64_V26_F40_FIXED400"
    json.dump(c,open(os.path.join(cfgdir,f"cfg_fx26_{k}.json"),"w"),indent=1); n+=1
print("configs",n, "pairs M01",len(json.load(open(os.path.join(cfgdir,"cfg_fx25_M01.json")))["exchange"]["pair_whitelist"]))