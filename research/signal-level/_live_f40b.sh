#!/bin/bash
ssh -o StrictHostKeyChecking=no -o ConnectTimeout=20 root@162.211.183.120 '
Q() { docker exec freqtrade sqlite3 /tmp/a.sqlite "$1"; }
echo "=== win/loss"
Q "select sum(close_profit_abs>0) win, sum(close_profit_abs<=0) loss, round(avg(case when close_profit_abs>0 then close_profit end)*100,3) avgwin, round(avg(case when close_profit_abs<=0 then close_profit end)*100,3) avgloss, round(sum(case when close_profit_abs>0 then close_profit_abs else 0 end),2) gw, round(-sum(case when close_profit_abs<=0 then close_profit_abs else 0 end),2) gl from trades where is_open=0;"
echo "=== worst 8"
Q "select pair, is_short, exit_reason, round(close_profit*100,2), round(close_profit_abs,2), round(stake_amount,2), round((julianday(close_date)-julianday(open_date))*24,2) from trades where is_open=0 order by close_profit_abs limit 8;"
echo "=== best 5"
Q "select pair, is_short, exit_reason, round(close_profit*100,2), round(close_profit_abs,2) from trades where is_open=0 order by close_profit_abs desc limit 5;"
echo "=== stake range"
Q "select round(min(stake_amount),2), round(avg(stake_amount),2), round(max(stake_amount),2) from trades;"
echo "=== fee/funding"
Q "select round(sum(fee_open_cost),2), round(sum(fee_close_cost),2), count(*) from trades where is_open=0;"
'