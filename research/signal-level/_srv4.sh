echo "== classes"
for d in E0V1E_v3 E0V1E64_V5_LIVE E0V1E64_V26_GATED_DYNAMIC_RECOVERY_LIVE; do
  echo "-- $d"; grep -h "^class " /root/ft_userdata/my-strategies/$d/*.py 2>/dev/null | head -5
done
echo "== bak.20261028 (replaced on Sep 8)"
grep -E "strategy|db-url" /root/ft_userdata/user_data/entrypoint_ai_lstm.sh.bak.20261028_084325
echo "== v5_live_20261103"
grep -E "strategy|db-url" /root/ft_userdata/user_data/entrypoint_ai_lstm.sh.v5_live_20261103
echo "== current"
grep -E "strategy|db-url" /root/ft_userdata/user_data/entrypoint_ai_lstm.sh