#!/bin/bash
ssh -o StrictHostKeyChecking=no -o ConnectTimeout=20 root@162.211.183.120 '
Q() { docker exec freqtrade sqlite3 /tmp/a.sqlite "$1"; }
echo "=== sd of per-trade ratio (live)"
Q "select round(avg(close_profit)*100,3) mean, round(sqrt(avg(close_profit*close_profit)-avg(close_profit)*avg(close_profit))*100,3) sd from trades where is_open=0;"
echo "=== long trades detail"
Q "select pair, exit_reason, round(open_rate,6), round(close_rate,6), round(close_profit*100,2), open_date, close_date from trades where is_open=0 and is_short=0;"
echo "=== PIEVERSE all trades"
Q "select pair, is_short, exit_reason, round(open_rate,6), round(close_rate,6), round(close_profit*100,2), open_date, close_date from trades where pair like \"PIEVERSE%\" order by open_date;"
echo "=== equity now / balance"
Q "select round(sum(close_profit_abs),2) from trades where is_open=0;"
'