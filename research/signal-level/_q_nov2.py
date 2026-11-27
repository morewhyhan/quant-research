import json,zipfile,io
import pandas as pd, numpy as np
Z="/mnt/d/crypto-data/bt_scaled_2026/backtest-result-2026-11-27_06-49-00.zip"
with zipfile.ZipFile(Z) as f:
    w=pd.read_feather(io.BytesIO(f.read([n for n in f.namelist() if "wallet" in n][0])))
    d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
print("monthly_profit:", json.dumps(st.get("monthly_profit",{}), ensure_ascii=False)[:600])
eq=w.assign(date=pd.to_datetime(w.date,utc=True)).set_index("date")["total_quote"].sort_index()
eq=eq[~eq.index.duplicated()]
for m in ["2026-09","2026-10","2026-11"]:
    s=eq[m]
    print(m,"首 %.0f 末 %.0f 高 %.0f 低 %.0f  区间涨幅 %+.1f%%  月内最大回撤 %.1f%%"%(
        s.iloc[0],s.iloc[-1],s.max(),s.min(),(s.iloc[-1]/s.iloc[0]-1)*100,
        ((s/s.cummax())-1).min()*100))
# 10 月上下半月
a=eq["2026-10-01":"2026-10-16"]; b=eq["2026-10-16":"2026-11-01"]
print("10月上: %.0f->%.0f %+.1f%%   10月下: %.0f->%.0f %+.1f%%"%(a.iloc[0],a.iloc[-1],(a.iloc[-1]/a.iloc[0]-1)*100,b.iloc[0],b.iloc[-1],(b.iloc[-1]/b.iloc[0]-1)*100))
# 11 月按每 5 天
for i in range(1,27,5):
    s=eq[f"2026-11-{i:02d}":f"2026-11-{min(i+4,26):02d}"]
    if len(s)>1: print("  11-%02d~%02d: %.0f -> %.0f  %+.1f%%"%(i,min(i+4,26),s.iloc[0],s.iloc[-1],(s.iloc[-1]/s.iloc[0]-1)*100))
# 若实盘是 45% 仓位, 同窗亏损会是多少
s=eq["2026-11-14 13:35":"2026-11-26 23:59"]
bt=(s.iloc[-1]/s.iloc[0]-1); print("\\n同窗回测 %.1f%% (仓位45%%) -> 折算满仓约 %.1f%% ; 实盘 -27.5%%"%(bt*100, bt/0.45*100))
