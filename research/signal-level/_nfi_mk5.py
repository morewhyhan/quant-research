import json
c=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/ft_ext_run/config_nfi.json"))
c["max_open_trades"]=5
c["bot_name"]="nfi2024_5"
json.dump(c, open("/mnt/c/Users/why/Desktop/ft_userdata/ft_ext_run/config_nfi5.json","w"), ensure_ascii=False, indent=2)
print("ok")