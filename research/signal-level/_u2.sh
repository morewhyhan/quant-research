cd /mnt/c/Users/why/Desktop/ft_userdata/user_data/data
for d in okx_*; do n=$(ls $d/futures 2>/dev/null | grep -c '5m-futures'); echo "$d $n"; done
echo "=== all 5m files across dirs (distinct coins)"
ls okx_*/futures/*5m-futures.feather 2>/dev/null | xargs -n1 basename | sed 's/_USDT_USDT.*//' | sort -u | wc -l