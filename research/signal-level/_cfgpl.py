import json, time, shutil
p="/root/ft_userdata/user_data/config.json"
shutil.copy(p, p+".bak."+time.strftime("%Y%m%d_%H%M%S"))
c=json.load(open(p))
c["exchange"].pop("_ft_has_params", None)
c["pairlists"]=[{
  "method":"Vol30dPairList",
  "number_assets":200,
  "lookback_period":30,
  "refresh_period":86400,
  "min_value":1000000,
}]
json.dump(c, open(p,"w"), indent=4, ensure_ascii=False)
print(json.dumps(c["pairlists"]))
