python3 - <<'EOF'
import json
c=json.load(open('/root/ft_userdata/user_data/config.json'))
for k in ('stake_amount','tradable_balance_ratio','max_open_trades','dry_run','timeframe','exchange'):
    v=c.get(k)
    print(k, v if not isinstance(v,dict) else list(v.keys()))
print('pair_whitelist', len(c.get('exchange',{}).get('pair_whitelist',[])))
EOF