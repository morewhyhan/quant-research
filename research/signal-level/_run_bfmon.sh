#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python -c "
import pandas as pd
t=pd.read_csv('/mnt/d/crypto-data/bt_bhist/trades.csv.gz',parse_dates=['close_date'],dtype={'month':str})
t['month']=t.month.astype(str).str.zfill(6); t['y']=t.close_date.dt.year
for y,g in t.groupby('y'): print(y, sorted(g.month.unique()))
" 2>&1 | tail -8