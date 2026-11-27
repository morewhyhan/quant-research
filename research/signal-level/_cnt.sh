for d in okx_2024 okx_2025_full_server_archive okx_2026_combined; do
  echo -n "$d "
  ls /mnt/c/Users/why/Desktop/ft_userdata/user_data/data/$d/futures/ | grep -c funding_rate
done
