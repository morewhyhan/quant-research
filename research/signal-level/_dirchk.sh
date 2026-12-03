#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/user_data/data
for d in okx_2025_full_server_archive okx_2026_full okx_2026_pool okx_2026_pool_live okx_2025_full_current_universe; do
  echo -n "$d: "
  ls "$d/futures" 2>/dev/null | wc -l
done
echo "--- btc range in 2025 archive"
.venv_dummy=1
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python -c "import pandas as pd;d=pd.read_feather('user_data/data/okx_2025_full_server_archive/futures/BTC_USDT_USDT-5m-futures.feather',columns=['date']);print(d.date.min(),d.date.max(),len(d))"