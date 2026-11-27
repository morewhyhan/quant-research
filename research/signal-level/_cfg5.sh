python3 - <<'EOF'
import json
files=["config.json.bak.20261028_084325","config.json.bak.before_new200_20261104","config.json.bak.before_fixed300_20261104","config.json.bak.before_true200_20261108","config.json"]
for f in files:
    d=json.load(open("/root/ft_userdata/user_data/"+f))
    w=d["exchange"]["pair_whitelist"]
    print(f, len(w), w[:4], "tbr", d.get("tradable_balance_ratio"))
EOF
