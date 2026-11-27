import json,zipfile,io
import pandas as pd
Z="/mnt/d/crypto-data/bt_scaled_2026/backtest-result-2026-11-27_06-49-00.zip"
with zipfile.ZipFile(Z) as f:
    w=pd.read_feather(io.BytesIO(f.read([n for n in f.namelist() if "wallet" in n][0])))
eq=w.assign(date=pd.to_datetime(w.date,utc=True)).set_index("date")["total_quote"].sort_index()
eq=eq[~eq.index.duplicated()]
print("全年最高点:", eq.idxmax(), "%.0f"%eq.max())
pre=eq[:eq.idxmax()]; print("前一个高点前后:")
print(pre.tail(3))
print("\\n11-14 附近:")
print(eq["2026-11-13":"2026-11-15"].resample("6h").last())
print("\\n距最高点回撤: 最高后最低 %.0f (%.0f%%)"%((eq[eq.index>eq.idxmax()].min()), (eq[eq.index>eq.idxmax()].min()/eq.max()-1)*100))
