#!/bin/bash
ssh -o StrictHostKeyChecking=no -o ConnectTimeout=20 root@162.211.183.120 '
set -e
docker exec freqtrade sh -c "cp /freqtrade/user_data/trades_f40scaled_live.sqlite /tmp/a.sqlite; cp /freqtrade/user_data/trades_f40scaled_live.sqlite-wal /tmp/a.sqlite-wal 2>/dev/null || true; cp /freqtrade/user_data/trades_f40scaled_live.sqlite-shm /tmp/a.sqlite-shm 2>/dev/null || true"
Q() { docker exec freqtrade sqlite3 /tmp/a.sqlite "$1"; }
echo "=== totals"
Q "select count(*) n, round(sum(close_profit_abs),2) pnl, round(sum(close_profit)*100,2) pct_sum, min(open_date), max(close_date) from trades where is_open=0;"
echo "=== open"
Q "select pair, is_short, round(stake_amount,2), open_date, round((julianday(\"now\")-julianday(open_date))*24,2) h from trades where is_open=1;"
echo "=== by side"
Q "select is_short, count(*), round(sum(close_profit_abs),2), round(avg(close_profit)*100,3) from trades where is_open=0 group by 1;"
echo "=== by exit reason"
Q "select exit_reason, count(*), round(sum(close_profit_abs),2), round(avg(close_profit)*100,3), round(avg((julianday(close_date)-julianday(open_date))*24),2) from trades where is_open=0 group by 1 order by 3;"
echo "=== daily"
Q "select date(close_date) d, count(*), round(sum(close_profit_abs),2) from trades where is_open=0 group by 1 order by 1;"
echo "=== balance"
Q "select * from bt_results limit 1;" 2>/dev/null || true
'