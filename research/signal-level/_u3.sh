df -h /mnt/c | tail -1; free -g | head -2
cd /mnt/c/Users/why/Desktop/ft_userdata/user_data/data
for d in okx_2026_combined okx_2026_octnov okx_2026_octnov2 okx_2026_full okx_2026_tail okx_12m_archive okx_recent_5m; do
  f=$(ls $d/futures/*5m-futures.feather 2>/dev/null | head -1)
  echo "$d -> $(basename $f 2>/dev/null)"
done