L=/root/ft_userdata/user_data/logs/freqtrade_fixed200_live.log
ls -la $L
echo "=== head ==="; head -3 $L
echo "=== count errors ==="; grep -cE "ERROR" $L || true
echo "=== last error ==="; grep -E "ERROR" $L | tail -2
echo "=== now ==="; date -u
echo "=== whitelist count in config ==="; python3 -c "import json;c=json.load(open('/root/ft_userdata/user_data/config.json'));print('blacklist',len(c.get('pair_blacklist',[])),'pairlists',c.get('pairlists'))"
echo "=== heartbeat ==="; grep "heartbeat" $L | tail -2
echo "=== open trades ==="; docker exec freqtrade python3 -c "
import sqlite3;c=sqlite3.connect('/freqtrade/user_data/trades_fixed200_live.sqlite')
print('count', c.execute('select count(*) from trades').fetchone())
for r in c.execute('select pair,is_short,open_date,stake_amount,amount,open_rate from trades'): print(r)
"