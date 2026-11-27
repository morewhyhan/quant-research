import sqlite3, pandas as pd, numpy as np
_f=pd.read_feather("/tmp/btc_okx_daily.feather")
print(_f.columns.tolist(), _f.shape, _f.head(2))
BTC=_f.set_index(_f.columns[0])["close"]
BTC.index=pd.to_datetime(BTC.index,utc=True)
def load(db):
    c=sqlite3.connect(f"file:{db}?mode=ro",uri=True)
    t=pd.read_sql("select pair,open_date,close_date,is_short,close_profit_abs as pnl,close_profit,stake_amount,exit_reason from trades where close_date is not null order by close_date",c)
    t["close_date"]=pd.to_datetime(t["close_date"],utc=True); t["open_date"]=pd.to_datetime(t["open_date"],utc=True)
    return t
for db,label,start in [("/tmp/trades_f40scaled_live.sqlite","F40SCALED(288.74 起)",288.74),
                       ("/tmp/trades_e0v1e_v3_live.sqlite","v3 动态版(1000 起)",1000.0)]:
    t=load(db); t["d"]=t["close_date"].dt.floor("D")
    daily=t.groupby("d")["pnl"].sum()
    idx=pd.date_range(daily.index.min(),daily.index.max(),freq="1D",tz="UTC")
    daily=daily.reindex(idx).fillna(0.0); eq=start+daily.cumsum()
    r=eq.pct_change().dropna(); rb=BTC.pct_change().reindex(r.index).dropna()
    j=pd.concat([r,rb],axis=1,keys=["s","b"]).dropna()
    c=np.corrcoef(j.s,j.b)[0,1]; beta=np.polyfit(j.b,j.s,1)[0]
    b0=BTC.reindex(idx).dropna()
    print(f"== {label}  {t.close_date.min().date()}~{t.close_date.max().date()}  {len(t)} 笔  净 {t.pnl.sum():+.2f} U ({t.pnl.sum()/start*100:+.1f}%)  末 {eq.iloc[-1]:.2f}")
    print(f"   日收益 vs BTC: 相关 {c:+.3f}  beta {beta:+.3f}  n={len(j)}  BTC区间 {b0.iloc[-1]/b0.iloc[0]-1:+.1%}")
    up=j.b>0; dn=j.b<0
    print(f"   BTC 涨 {up.sum()} 天: 日均 {j.s[up].mean()*100:+.3f}%  累计 {j.s[up].sum()*100:+.2f}%  正收益天数 {(j.s[up]>0).mean()*100:.0f}%")
    print(f"   BTC 跌 {dn.sum()} 天: 日均 {j.s[dn].mean()*100:+.3f}%  累计 {j.s[dn].sum()*100:+.2f}%  正收益天数 {(j.s[dn]>0).mean()*100:.0f}%")
    m=pd.DataFrame({"s":j.s,"b":j.b}).resample("MS").sum()
    print("   月: " + " | ".join(f"{i.strftime('%Y-%m')} 策略{v.s*100:+.1f}% BTC{v.b*100:+.1f}%" for i,v in m.iterrows()))
    big=j[j.b.abs()>0.03]
    print(f"   |BTC日涨跌|>3% 的 {len(big)} 天: " + " ".join(f"{i.strftime('%m-%d')} BTC{v.b*100:+.1f}%/策{v.s*100:+.1f}%" for i,v in big.iterrows()))
    sh=t[t.is_short]; lo=t[~t.is_short]
    print(f"   方向: 空 {len(sh)} 笔 {sh.pnl.sum():+.2f}   多 {len(lo)} 笔 {lo.pnl.sum():+.2f}")
    print()
