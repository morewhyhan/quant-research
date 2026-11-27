
import zipfile,json,glob
import numpy as np,pandas as pd
z="/mnt/d/crypto-data/bt_prior_2025/backtest-result-2026-11-27_07-08-37.zip"
f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
def ft(o):
    if isinstance(o,dict):
        if "trades" in o and isinstance(o["trades"],list): return o["trades"]
        for v in o.values():
            x=ft(v)
            if x: return x
t=pd.DataFrame(ft(d))
print("2025 干净池(2024 前200) bt_prior_2025: 笔数",len(t),"总收益 %.1f%%"%((t.profit_abs.sum())/1000*100))
print("profit_abs 合计 %.1f"%(t.profit_abs.sum()))
print("月份", pd.to_datetime(t.close_date).dt.month.value_counts().sort_index().to_dict())
print("每笔均值 %.3f%%"%(t.profit_ratio.mean()*100))
