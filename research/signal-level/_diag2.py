import json, os, subprocess
c = json.load(open('/root/ft_userdata/user_data/config.private.json'))
print("keys:", list(c.keys()))
ex = c.get('exchange', {})
print("pair_whitelist in private:", 'pair_whitelist' in ex, len(ex.get('pair_whitelist', [])))
print("strategy:", c.get('strategy'))
print("trading_mode:", c.get('trading_mode'), c.get('margin_mode'))
print("timeframe:", c.get('timeframe'))
print("protections:", c.get('protections'))
print("order_types:", c.get('order_types'))
print("stake_amount:", c.get('stake_amount'), "max_open:", c.get('max_open_trades'))
paths = [
 '/root/ft_userdata/my-strategies/E0V1E64_V26_F40SCALED_LIVE/',
 '/root/ft_userdata/user_data/',
]
for p in paths:
    for f in ['E0V1E64_V26_F40SCALED_LIVE.py', 'E0V1E64_V26_GATED_DYNAMIC_RECOVERY_LIVE.py', 'E0V1E_v3.py', 'v26_2x2_common.py', 'vol_scale_common.py']:
        fp = os.path.join(p, f)
        if os.path.exists(fp):
            import datetime
            print("%-70s %s" % (fp, datetime.datetime.fromtimestamp(os.path.getmtime(fp))))
