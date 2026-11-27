import json,zipfile,io
import pandas as pd
Z="/mnt/d/crypto-data/bt_scaled_2026/backtest-result-2026-11-27_06-49-00.zip"
with zipfile.ZipFile(Z) as f:
    d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
tr=pd.DataFrame(st["trades"]); tr["close_ts"]=pd.to_datetime(tr.close_date,utc=True)
tr["open_ts"]=pd.to_datetime(tr.open_date,utc=True)
w=tr[(tr.open_ts>=pd.Timestamp("2026-07-07",tz="UTC"))&(tr.open_ts<pd.Timestamp("2026-11-14",tz="UTC"))]
print("F40SCALED 同窗开仓 %d 笔 净 %+.1f USDT"%(len(w),w.profit_abs.sum()))
for m in ["2026-07","2026-08","2026-09","2026-10","2026-11"]:
    s=w[w.close_ts.dt.strftime("%Y-%m")==m]
    print("  %s %3d 笔 净 %+8.1f  均 %+6.2f%%"%(m,len(s),s.profit_abs.sum(),s.profit_ratio.mean()*100 if len(s) else 0))
print()
print("F40 全年 loss_half_recovery 笔数 %d 净 %+.1f"%((tr.exit_reason=="loss_half_recovery").sum(),tr.loc[tr.exit_reason=="loss_half_recovery","profit_abs"].sum()))
g=w.groupby("exit_reason").agg(n=("profit_abs","size"),net=("profit_abs","sum"),avg=("profit_ratio","mean"))
for k,r in g.sort_values("net").iterrows():
    print("  %-24s %3d 笔 %+8.1f 均 %+6.2f%%"%(k,r.n,r.net,r.avg*100))
