python3 - <<'EOF'
import json
a=json.load(open("/root/ft_userdata/user_data/config.json.bak.before_new200_20261104"))
b=json.load(open("/root/ft_userdata/user_data/config.json"))
wa=a["exchange"]["pair_whitelist"]; wb=b["exchange"]["pair_whitelist"]
json.dump(wa, open("/tmp/w198.json","w"))
print("198 list n=",len(wa))
print("in 198 not in 200:", len(set(wa)-set(wb)))
print(sorted(set(wa)-set(wb))[:40])
print("in 200 not in 198:", len(set(wb)-set(wa)))
EOF
