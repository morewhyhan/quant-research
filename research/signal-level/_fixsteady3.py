import json
p="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/live-steady/config.json"
c=json.load(open(p)); c["pairlists"][0]["number_assets"]=240; json.dump(c,open(p,"w"),indent=1)
sp="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/strategies/e0v1e/v26-2x2"
j=json.load(open(sp+"/E0V1E64_V26_STEADY12.json")); j["strategy_name"]="E0V1E64_V26_STEADY12"
json.dump(j,open(sp+"/E0V1E64_V26_STEADY12.json","w"),indent=1); print("ok")