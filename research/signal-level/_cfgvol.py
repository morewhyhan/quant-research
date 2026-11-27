import json, shutil, time
p="/root/ft_userdata/user_data/config.json"
shutil.copy(p, p+".bak."+time.strftime("%Y%m%d_%H%M%S"))
c=json.load(open(p))
ex=c.setdefault("exchange",{})
ex["_ft_has_params"]={"ohlcv_volume_currency":"base"}
json.dump(c, open(p,"w"), indent=4, ensure_ascii=False)
print(json.dumps(ex.get("_ft_has_params")))
print("pairlists:", json.dumps(c.get("pairlists")))
