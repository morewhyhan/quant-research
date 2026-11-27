echo "== v3 dir"
ls -la /root/ft_userdata/my-strategies/E0V1E_v3/
echo "== v3 log banner"
grep -m5 -E "Strategy:|Using resolved strategy" /root/ft_userdata/user_data/logs/freqtrade_e0v1e_v3_live.log.6 2>/dev/null
grep -m3 -E "Strategy:" /root/ft_userdata/user_data/logs/freqtrade_e0v1e_v3_live.log 2>/dev/null
echo "== class defs"
grep -n "^class \|stake_fraction\|stake_floor\|stake_amount\|max_open_trades" /root/ft_userdata/my-strategies/E0V1E_v3/*.py | head -40