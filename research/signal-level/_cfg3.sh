for f in config.json.bak.before_new200_20261104 config.json.bak.before_fixed300_20261104 config.json.bak.before_true200_20261108 config.json; do
  echo "=== $f ==="
  python3 - "$f" <<'EOF'
import json,sys
p="/root/ft_userdata/user_data/"+sys.argv[1]
d=json.load(open(p))
print("pairlists:", json.dumps(d.get("pairlists"), ensure_ascii=False)[:400])
w=d.get("exchange",{}).get("pair_whitelist",[])
print("whitelist n=",len(w), w[:6])
print("max_open_trades", d.get("max_open_trades"), "stake_amount", d.get("stake_amount"), "tbr", d.get("tradable_balance_ratio"))
EOF
done
echo "=== log pairs line ==="
grep -m3 -a "Whitelist with\|Using pairs\|pairs:" /root/ft_userdata/user_data/logs/freqtrade_v26_dynamic_recovery_live.log | cut -c1-300
