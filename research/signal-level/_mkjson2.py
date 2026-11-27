
import json,glob,os
p="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/strategies/e0v1e/v26-2x2/"
src=json.load(open(p+"E0V1E64_V26_F40_FINAL.json"))
print("keys",list(src.keys())[:5])
for nm in ("E0V1E64_V26_F20_NOFLOOR","E0V1E64_V26_F40_NOFLOOR"):
    d=json.loads(json.dumps(src)); d["strategy_name"]=nm
    json.dump(d,open(p+nm+".json","w"),indent=2)
    print("wrote",nm,"params",len(d.get("params",{})))
