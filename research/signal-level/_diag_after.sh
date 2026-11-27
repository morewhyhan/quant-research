#!/bin/bash
set -uo pipefail
echo "== boots =="
last -x reboot 2>/dev/null | head -4 || echo "(no wtmp)"
echo "== previous boot errors =="
journalctl -b -1 -p err --no-pager 2>/dev/null | tail -8 || echo "(no journal)"
echo "== this boot err =="
journalctl -b -p err --no-pager 2>/dev/null | tail -6 || echo "(no journal)"
echo "== trade count =="
docker exec freqtrade python3 - <<'PY'
import sqlite3
c=sqlite3.connect('/freqtrade/user_data/trades_fixed200_live.sqlite')
print("closed:", c.execute("select count(*), round(sum(close_profit_abs),2) from trades where is_open=0").fetchone())
print("open:", c.execute("select count(*) from trades where is_open=1").fetchone())
for r in c.execute("select id,pair,is_short,open_date,close_date,exit_reason,round(close_profit_abs,2) from trades order by id"):
    print(r)
PY
echo "== log noise since restart =="
docker logs --since 10m freqtrade 2>&1 | grep -cE "Exception in continuously_async_watch_ohlcv" || true
docker logs --since 10m freqtrade 2>&1 | grep -iE "error|exception" | grep -viE "websocket|watch_ohlcv|8443" | tail -5 || true
echo "== enable_ws knob =="
docker exec freqtrade grep -rn "enable_ws" /freqtrade/freqtrade --include="*.py" 2>/dev/null | head -5 || echo "(no knob)"