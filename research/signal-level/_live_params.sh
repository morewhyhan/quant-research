#!/bin/bash
ssh -o StrictHostKeyChecking=no -o ConnectTimeout=20 root@162.211.183.120 '
echo "=== strategy files"
ls /root/ft_userdata/my-strategies/E0V1E64_V26_F40SCALED_LIVE/
echo "=== params"
grep -nE "stake_fraction|stake_floor|stake_cap_ratio|vol_scale|low_boost|high_boost|recovery_divisor|min_worst_loss|cooldown|stop_duration" /root/ft_userdata/my-strategies/E0V1E64_V26_F40SCALED_LIVE/*.py | head -30
echo "=== log warnings/errors"
grep -cE "ERROR|WARNING" /root/ft_userdata/user_data/logs/freqtrade_f40scaled_live.log
grep -E "ERROR" /root/ft_userdata/user_data/logs/freqtrade_f40scaled_live.log | tail -8
echo "=== balance"
docker exec freqtrade sqlite3 /tmp/a.sqlite "select round(sum(close_profit_abs),2) pnl_closed from trades where is_open=0;"
'