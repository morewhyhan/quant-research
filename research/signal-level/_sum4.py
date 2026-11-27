
import zipfile,json,glob
import numpy as np,pandas as pd
def load(z):
    f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    def ft(o):
        if isinstance(o,dict):
            if "trades" in o and isinstance(o["trades"],list): return o["trades"]
            for v in o.values():
                x=ft(v)
                if x: return x
    return pd.DataFrame(ft(d))
for z,lab in [("/mnt/d/crypto-data/bt_fin_2025-2026-11-19_04-24-59.zip","2025含前视"),
              ("/mnt/d/crypto-data/bt_prior_2025/backtest-result-2026-11-27_07-08-37.zip","2025无前视"),
              ("/mnt/d/crypto-data/bt_scaled_2026/backtest-result-2026-11-27_06-49-00.zip","2026含前视")]:
    t=load(z)
    print("%-12s 笔数 %4d  盈亏合计 %8.1f  每笔均值 %.3f%%  首笔 %s 末笔 %s"%(lab,len(t),t.profit_abs.sum(),t.profit_ratio.mean()*100,str(t.open_date.min())[:10],str(t.close_date.max())[:10]))
