#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
echo "== qv csv head =="; head -2 /mnt/d/crypto-data/bin_monthly_qv.csv; wc -l /mnt/d/crypto-data/bin_monthly_qv.csv
echo "== months in csv =="; python3 -c "import csv,collections;r=list(csv.DictReader(open(\"/mnt/d/crypto-data/bin_monthly_qv.csv\")));print(sorted({x[\"month\"] for x in r})[:5], sorted({x[\"month\"] for x in r})[-5:]);print(len(r))"
echo "== pools json =="; python3 -c "import json;d=json.load(open(\"/mnt/d/crypto-data/bin_pools_2025.json\"));print(list(d)[:6]);print(len(d.get(\"pools\",{})))"
echo "== slice script =="; sed -n 1,60p quant-research/research/signal-level/_bin_slice.py