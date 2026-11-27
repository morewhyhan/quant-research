import json,zipfile,io
import pandas as pd, numpy as np
Z="/mnt/d/crypto-data/bt_scaled_2026/backtest-result-2026-11-27_06-49-00.zip"
with zipfile.ZipFile(Z) as f:
    w=pd.read_feather(io.BytesIO(f.read([n for n in f.namelist() if "wallet" in n][0])))
    d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
tr=pd.DataFrame(st["trades"]); tr["close_ts"]=pd.to_datetime(tr.close_date,utc=True)
eq=w.assign(date=pd.to_datetime(w.date,utc=True)).set_index("date")["total_quote"].sort_index()
eq=eq[~eq.index.duplicated()]
d_oct=eq["2026-10-01":"2026-11-01"]; d_nov=eq["2026-11-01":]
print("10月: %.0f -> %.0f  %+.1f%%"%(d_oct.iloc[0],d_oct.iloc[-1],(d_oct.iloc[-1]/d_oct.iloc[0]-1)*100))
print("11月: %.0f -> %.0f  %+.1f%%"%(d_nov.iloc[0],d_nov.iloc[-1],(d_nov.iloc[-1]/d_nov.iloc[0]-1)*100))
# 分段看 11 月
for a,b in [("2026-11-01","2026-11-08"),("2026-11-08","2026-11-15"),("2026-11-15","2026-11-22"),("2026-11-22","2026-11-27")]:
    s=eq[a:b]
    if len(s)>1: print(f"  {a}~{b}: {s.iloc[0]:.0f} -> {s.iloc[-1]:.0f}  {(s.iloc[-1]/s.iloc[0]-1)*100:+.1f}%")
# 与实盘同窗 11-14 13:35 -> 11-26
s=eq["2026-11-14 13:35":"2026-11-26 23:59"]
print("\\n同窗 11-14 13:35 ~ 11-26: %.0f -> %.0f  %+.1f%%"%(s.iloc[0],s.iloc[-1],(s.iloc[-1]/s.iloc[0]-1)*100))
t=tr[(tr.close_ts>=pd.Timestamp("2026-11-14 13:35",tz="UTC"))&(tr.close_ts<=pd.Timestamp("2026-11-26 23:59",tz="UTC"))]
print("同窗笔数",len(t)," 净 %+.1f USDT"%t.profit_abs.sum())
print("\\n该窗口最差 8 笔:")
for _,r in t.nsmallest(8,"profit_ratio").iterrows():
    print(f"  {r['pair']:16s} {pd.to_datetime(r.open_date).strftime('%m-%d %H:%M')} {r.profit_ratio*100:+6.2f}% {r.profit_abs:+8.1f}U {r.exit_reason} stake {r.stake_amount:.1f}")
print("\\n10 月最差 5 笔:")
o=tr[(tr.close_ts>=pd.Timestamp("2026-10-01",tz="UTC"))&(tr.close_ts<pd.Timestamp("2026-11-01",tz="UTC"))]
for _,r in o.nsmallest(5,"profit_ratio").iterrows():
    print(f"  {r['pair']:16s} {pd.to_datetime(r.open_date).strftime('%m-%d %H:%M')} {r.profit_ratio*100:+6.2f}% {r.profit_abs:+8.1f}U {r.exit_reason}")
print("\\n11月 stake 均值 %.1f  权益均值 %.1f"%(t.stake_amount.mean(), s.mean()))
