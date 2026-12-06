import json
base=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/ft_ext_run/config_nfi.json"))
base["exchange"]["pair_whitelist"]=[p+"/USDT:USDT" for p in ["BTC","ETH","SOL","XRP","ADA","DOGE","AVAX","LINK","BNB","TON"]]
for n,mo in ((1,1),(5,5)):
    c=dict(base)
    c["max_open_trades"]=mo
    c["bot_name"]="nfi25maj%d"%n
    json.dump(c, open("/mnt/c/Users/why/Desktop/ft_userdata/ft_ext_run/config_nfi25maj%d.json"%n,"w"), ensure_ascii=False, indent=2)
print("ok")