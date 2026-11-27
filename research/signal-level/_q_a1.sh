#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/user_data/data
for d in okx_2024 okx_2025_full_server_archive okx_2026_full okx_2026_combined okx_12m_archive okx_2024_2025_mtf; do
  n=$(ls $d/futures/*.feather 2>/dev/null | wc -l)
  echo "$d $n"
done
echo "--- universes files:"
find /mnt/c/Users/why/Desktop/ft_userdata -maxdepth 4 -name 'universes*.json' 2>/dev/null
