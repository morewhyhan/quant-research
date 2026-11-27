for f in /root/ft_userdata/user_data/config.json.bak.20261028_084325 /root/ft_userdata/user_data/config.json; do
  echo "== $f"
  grep -n 'process_throttle_secs\|stake_amount\|max_open_trades\|tradable_balance_ratio' $f | head
done
