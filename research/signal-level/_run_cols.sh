#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python -c "import pandas as pd; d=pd.read_csv('/mnt/d/crypto-data/bt_bhist/monthly_returns.csv',dtype={'month':str}); print(d.columns.tolist()); print(d.head(3).to_string())"