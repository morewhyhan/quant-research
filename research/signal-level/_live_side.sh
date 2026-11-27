#!/bin/bash
ssh -o StrictHostKeyChecking=no -o ConnectTimeout=15 root@162.211.183.120 '
docker exec freqtrade sqlite3 /freqtrade/user_data/trades_e0v1e_v3_live.sqlite "select is_short as s, count(*) as n, round(sum(close_profit_abs),2) as pnl from trades group by is_short;"
echo "--- exit reasons by side"
docker exec freqtrade sqlite3 /freqtrade/user_data/trades_e0v1e_v3_live.sqlite "select is_short, exit_reason, count(*), round(sum(close_profit_abs),2) from trades group by 1,2 order by 1,4;"
'