#!/bin/bash
ssh -o StrictHostKeyChecking=no root@162.211.183.120 "L=/root/ft_userdata/user_data/logs/freqtrade_f40scaled_live.log
echo '=== signal-ish lines'; grep -c 'signal' \$L
grep -oE '(Long|Short|Buy|Sell) signal[^,]{0,60}' \$L | sort | uniq -c | sort -rn | head -10
echo '=== skipped reasons'; grep -oE 'Not entering[^,]{0,60}|not enough[^,]{0,60}|Insufficient[^,]{0,40}|cooldown[^,]{0,30}' \$L | sort | uniq -c | sort -rn | head -10
echo '=== entry lines'; grep -c 'Executing' \$L
echo '=== last 3 entries'; grep 'Executing' \$L | tail -3"