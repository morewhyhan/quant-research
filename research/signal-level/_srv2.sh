cd /root/ft_userdata/user_data
echo "=== config.json (key fields) ==="
python3 - <<'EOF'
import json
c=json.load(open('/root/ft_userdata/user_data/config.json'))
for k in ["max_open_trades","stake_amount","tradable_balance_ratio","dry_run","dry_run_wallet","timeframe","strategy","fee","pairlists","protections","exchange"]:
    v=c.get(k)
    if k=="exchange" and isinstance(v,dict):
        v={kk:vv for kk,vv in v.items() if kk in ("name","pair_whitelist","trading_mode","margin_mode","ccxt_config","ccxt_async_config") and kk!="pair_whitelist"}
    print(k,"=",json.dumps(v)[:300])
print("whitelist_n=",len(c.get("exchange",{}).get("pair_whitelist",[])))
EOF
echo "=== private cfg ==="
python3 -c "import json;print(list(json.load(open('/root/ft_userdata/user_data/config.private.json')).keys()))"
echo "=== open trades / balance ==="
docker exec freqtrade python3 - <<'EOF'
import sqlite3
c=sqlite3.connect('/freqtrade/user_data/trades_f40scaled_live.sqlite')
print("open:",c.execute("select count(*) from trades where is_open=1").fetchone())
print("closed:",c.execute("select count(*) from trades where is_open=0").fetchone())
print("sum:",c.execute("select round(sum(close_profit_abs),2) from trades where is_open=0").fetchone())
print("max close date:",c.execute("select max(close_date) from trades").fetchone())
for r in c.execute("select pair,is_short,open_date,stake_amount from trades where is_open=1"): print(" open trade",r)
EOF
echo "=== log tail ==="
tail -5 /root/ft_userdata/user_data/logs/freqtrade_f40scaled_live.log
