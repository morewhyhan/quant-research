#!/bin/bash
ssh root@162.211.183.120 'docker exec freqtrade sh -c "cp /freqtrade/user_data/trades_f40scaled_live.sqlite /tmp/n.sqlite; cp /freqtrade/user_data/trades_f40scaled_live.sqlite-wal /tmp/n.sqlite-wal 2>/dev/null; sqlite3 -header -csv /tmp/n.sqlite "select pair,open_date,close_date,is_short,enter_tag,exit_reason,stake_amount,close_profit,close_profit_abs,duration from trades order by open_date""' > /tmp/live_trades.csv
wc -l < /tmp/live_trades.csv
head -2 /tmp/live_trades.csv
