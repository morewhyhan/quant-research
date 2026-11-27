echo "== logs"
ls -la /root/ft_userdata/user_data/logs/ 2>/dev/null | awk '{print $5, $6, $7, $8, $9}'
echo "== db ranges"
for f in /root/ft_userdata/user_data/*.sqlite; do
  echo "-- $f"
  sqlite3 "$f" "select count(*), min(open_date), max(close_date) from trades;" 2>/dev/null
done