#!/bin/bash
docker exec -i freqtrade python3 - <<'PY'
import sqlite3
c=sqlite3.connect('/freqtrade/user_data/trades_fixed200_live.sqlite')
print("closed:", c.execute("select count(*), round(coalesce(sum(close_profit_abs),0),2) from trades where is_open=0").fetchone())
print("open:", c.execute("select count(*) from trades where is_open=1").fetchone())
for r in c.execute("select id,pair,is_short,open_date,close_date,exit_reason,round(stake_amount,2),round(coalesce(close_profit_abs,0),2) from trades order by id"):
    print(r)
PY
echo "== balance =="
docker exec -i freqtrade python3 - <<'PY'
import json,ccxt
p=json.load(open('/freqtrade/user_data/config.private.json'))['exchange']
e=ccxt.okx({'apiKey':p['key'],'secret':p['secret'],'password':p['password'],'options':{'defaultType':'swap'}})
b=e.fetch_balance()['USDT']; print("total",b['total'],"free",b['free'],"used",b['used'])
PY