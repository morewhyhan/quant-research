import json
p="/root/ft_userdata/user_data/config.json"
c=json.load(open(p))
c["pairlists"]=[{"method":"StaticPairList"}]
if not c["exchange"].get("pair_whitelist"):
    c["exchange"]["pair_whitelist"]=["BTC/USDT:USDT","ETH/USDT:USDT","SOL/USDT:USDT","XRP/USDT:USDT","DOGE/USDT:USDT"]
json.dump(c, open(p,"w"), indent=4, ensure_ascii=False)
print("pairlists:",c["pairlists"],"wl:",len(c["exchange"]["pair_whitelist"]))
