import json,zipfile,io,os
import pandas as pd
FUT="/mnt/d/crypto-data/binance-um-5m/futures"
def sym(p): return p.split("/")[0]+"_USDT_USDT"
def daily(s):
    f=f"{FUT}/{s}-5m-futures.feather"
    if not os.path.exists(f): return None
    x=pd.read_feather(f,columns=["date","close"]).set_index("date")["close"]
    return x.resample("1D").last()
z="/mnt/d/crypto-data/bt_fin_2025-2026-11-19_04-24-59.zip"
with zipfile.ZipFile(z) as f:
    w=pd.read_feather(io.BytesIO(f.read([n for n in f.namelist() if "wallet" in n][0])))
    d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
tr=pd.DataFrame(st["trades"]); tr["close_ts"]=pd.to_datetime(tr.close_date,utc=True)
eq=w.assign(date=pd.to_datetime(w.date,utc=True)).set_index("date")["total_quote"].sort_index()
eqd=eq.resample("1D").last()
idx=eqd.index
btc=daily("BTC_USDT_USDT").reindex(idx).ffill()
rs=[]
for p in sorted(set(tr.pair)):
    x=daily(sym(p))
    if x is not None: rs.append(x.reindex(idx).ffill().pct_change())
R=pd.concat(rs,axis=1)
df=pd.DataFrame({"s":eqd.pct_change(),"b":btc.pct_change(),"a":R.mean(axis=1)}).dropna()
print("天数",len(df),"币",R.shape[1])
def mo(x): return (1+x).groupby(x.index.tz_localize(None).to_period("M")).prod()-1
S,B,A=mo(df.s),mo(df.b),mo(df.a)
print(f"{'月份':8s}{'策略':>9s}{'BTC':>9s}{'山寨':>9s}{'笔数':>6s}{'月内最差日':>10s}")
for m in S.index:
    n=int((tr.close_ts.dt.tz_localize(None).dt.to_period("M")==m).sum())
    sd=df.s[df.s.index.tz_localize(None).to_period("M")==m]
    print(f"{str(m):8s}{S[m]*100:+8.1f}%{B[m]*100:+8.1f}%{A[m]*100:+8.1f}%{n:6d}{sd.min()*100:+9.1f}%")
print(f"{'全年':8s}{((1+df.s).prod()-1)*100:+8.1f}%{((1+df.b).prod()-1)*100:+8.1f}%{((1+df.a).prod()-1)*100:+8.1f}%{len(tr):6d}")
