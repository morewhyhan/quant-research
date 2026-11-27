import json
p="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/live-steady/config.json"
c=json.load(open(p)); c["pairlists"][0]["number_assets"]=260
json.dump(c,open(p,"w"),indent=1)
print(c["pairlists"][0], c["strategy"])