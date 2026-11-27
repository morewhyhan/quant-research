
import json,glob,os,subprocess,sys
p="/mnt/c/Users/why/Desktop/ft_userdata/"
base=json.load(open(p+"quant-research/data/private/cfg_2026_pool.json"))
# 每季度一个配置，减半内存；无地板+比例仓位 → 系统尺度不变，季度收益可连乘
qs=[("Q1","20260101","20260401"),("Q2","20260401","20260701"),("Q3","20260701","20261001"),("Q4","20261001","20261127")]
for name,a,b in qs:
    d=json.loads(json.dumps(base))
    d["exchange"]["pair_whitelist"]=base["exchange"]["pair_whitelist"]
    cfg=p+f"quant-research/data/private/cfg_pool_{name}.json"
    json.dump(d,open(cfg,"w"))
    print(name,a,b,len(d["exchange"]["pair_whitelist"]))
