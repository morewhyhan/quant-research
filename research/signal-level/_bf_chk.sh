#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
echo "== disk =="; df -h /mnt/d | tail -1
echo "== binance data =="; ls /mnt/d/crypto-data/binance-um-5m/futures | head -3; ls /mnt/d/crypto-data/binance-um-5m/futures | wc -l
echo "== existing cfg =="; cat quant-research/data/private/cfg_b200_25_M01.json
echo "== qv csv =="; head -3 /mnt/d/crypto-data/bin_monthly_qv.csv; wc -l /mnt/d/crypto-data/bin_monthly_qv.csv
echo "== pools json =="; python3 -c "import json;d=json.load(open(\"/mnt/d/crypto-data/bin_pools_2025.json\"));print(list(d.keys())[:5]);print({k:(len(v) if isinstance(v,list) else type(v).__name__) for k,v in list(d.items())[:4]})"