import json,zipfile,io
import pandas as pd
Z="/mnt/d/crypto-data/bt_scaled_2026/backtest-result-2026-11-27_06-49-00.zip"
with zipfile.ZipFile(Z) as f:
    d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
tr=pd.DataFrame(st["trades"]); tr["close_ts"]=pd.to_datetime(tr.close_date,utc=True)
print("全年 1350 笔：≤-13%% 的 %d 笔 (%.1f%%)，≤-15%% 的 %d 笔 (%.1f%%)"%(
 (tr.profit_ratio<=-0.13).sum(),(tr.profit_ratio<=-0.13).mean()*100,
 (tr.profit_ratio<=-0.15).sum(),(tr.profit_ratio<=-0.15).mean()*100))
s=tr[(tr.close_ts>=pd.Timestamp("2026-11-14 13:35",tz="UTC"))&(tr.close_ts<=pd.Timestamp("2026-11-27",tz="UTC"))]
print("同窗 %d 笔：≤-13%% 的 %d 笔 (%.1f%%)"%(len(s),(s.profit_ratio<=-0.13).sum(),(s.profit_ratio<=-0.13).mean()*100))
print("同窗空单 %d 多单 %d"%((s.is_short==1).sum(),(s.is_short==0).sum()))
print("全年最差 5 笔:", ["%s %.1f%%"%(r['pair'].split('/')[0],r.profit_ratio*100) for _,r in tr.nsmallest(5,'profit_ratio').iterrows()])
