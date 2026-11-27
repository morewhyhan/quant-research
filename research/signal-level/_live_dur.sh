#!/bin/bash
ssh -o StrictHostKeyChecking=no -o ConnectTimeout=15 root@162.211.183.120 '
DB=/freqtrade/user_data/trades_e0v1e_v3_live.sqlite
docker exec freqtrade sqlite3 $DB "select round(avg((julianday(close_date)-julianday(open_date))*24),2) as avg_h, min((julianday(close_date)-julianday(open_date))*24), max((julianday(close_date)-julianday(open_date))*24) from trades;"
echo "--- by exit reason: n, avg_hours, avg_profit_ratio"
docker exec freqtrade sqlite3 $DB "select exit_reason, count(*), round(avg((julianday(close_date)-julianday(open_date))*24),2), round(avg(close_profit)*100,3) from trades group by 1 order by 4;"
'