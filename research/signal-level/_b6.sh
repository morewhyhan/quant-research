#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
echo "== exchange block of OKX cfg =="
python3 - <<'PY'
import json
c=json.load(open('quant-research/data/private/cfg_20025_M01.json'))
print(json.dumps({k:c[k] for k in ('exchange','pairlists','dataformat_ohlcv','user_data_dir') if k in c}, indent=1)[:1800])
print("whitelist:", len(c['exchange'].get('pair_whitelist',[])))
PY
echo "== proxy test binance fapi =="
curl -s -m 20 -x http://127.0.0.1:10810 -o /dev/null -w "%{http_code}\n" https://fapi.binance.com/fapi/v1/time
curl -s -m 20 -o /dev/null -w "direct %{http_code}\n" https://fapi.binance.com/fapi/v1/time
echo "== sample feather =="
python3 - <<'PY'
import pandas as pd
p='/mnt/d/crypto-data/binance-um-5m/futures/ETH_USDT_USDT-5m-futures.feather'
df=pd.read_feather(p)
print(df.shape, list(df.columns))
print(df['date'].min(), df['date'].max())
PY