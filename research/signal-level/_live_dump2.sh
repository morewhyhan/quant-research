#!/bin/bash
cat > /tmp/q.sql <<'EOF'
.mode csv
.headers on
select pair,is_short,exit_reason,close_profit,close_profit_abs,stake_amount,open_date,close_date from trades where is_open=0;
EOF
scp -q /tmp/q.sql root@162.211.183.120:/tmp/q.sql
ssh -o StrictHostKeyChecking=no root@162.211.183.120 "docker cp /tmp/q.sql freqtrade:/tmp/q.sql >/dev/null; docker exec freqtrade sqlite3 /tmp/a.sqlite '.read /tmp/q.sql'" > /tmp/live_trades.csv
wc -l /tmp/live_trades.csv; head -2 /tmp/live_trades.csv