import sqlite3, pandas as pd, numpy as np, glob, os
OKX="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_combined/futures"
OKX2="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_recent_5m/futures"
def btc_daily():
    d=[]
    for p in [f"{OKX}/BTC_USDT_USDT-5m-futures.feather", f"{OKX2}/BTC_USDT_USDT-5m-futures.feather"]:
        if os.path.exists(p): d.append(pd.read_feather(p,columns=["date","close"]).set_index("date")["close"])
    s=pd.concat(d); s=s[~s.index.duplicated(keep="last")].sort_index()
    return s.resample("1D").last()
def load(db):
    c=sqlite3.connect(f"file:{db}?mode=ro",uri=True)
    t=pd.read_sql("select pair,open_date,close_date,is_short,profit_abs,profit_ratio,stake_amount,exit_reason from trades where close_date is not null order by close_date",c)
    t["close_date"]=pd.to_datetime(t["close_date"],utc=True); t["open_date"]=pd.to_datetime(t["open_date"],utc=True)
    return t
BTC=btc_daily()
for db,label,start in [("/tmp/trades_f40scaled_live.sqlite","F40SCALED",288.74),
                       ("/tmp/trades_e0v1e_v3_live.sqlite","v3 动态版",None)]:
    t=load(db)
    t["d"]=t["close_date"].dt.floor("D")
    daily=t.groupby("d")["profit_abs"].sum()
    idx=pd.date_range(daily.index.min(),daily.index.max(),freq="1D",tz="UTC")
    daily=daily.reindex(idx).fillna(0.0)
    eq=(start+daily.cumsum()) if start else (1000+daily.cumsum())
    r=eq.pct_change().replace([np.inf,-np.inf],np.nan).dropna()
    rb=BTC.pct_change().reindex(r.index)
    ok=r.notna()&rb.notna(); rr,xx=r[ok],rb[ok]
    c=np.corrcoef(rr,xx)[0,1]
    print(f"== {label}: {t.shape[0]} 笔  {t.close_date.min().date()} ~ {t.close_date.max().date()}  净 {t.profit_abs.sum():+.2f} U")
    print(f"   日收益 vs BTC 日收益: 相关 {c:+.3f}  n={len(rr)}天")
    up=xx>0; dn=xx<0
    print(f"   BTC涨 {up.sum()} 天: 策略日均 {rr[up].mean()*100:+.3f}%  合计 {rr[up].sum()*100:+.2f}pp  胜率 {(rr[up]>0).mean()*100:.0f}%")
    print(f"   BTC跌 {dn.sum()} 天: 策略日均 {rr[dn].mean()*100:+.3f}%  合计 {rr[dn].sum()*100:+.2f}pp  胜率 {(rr[dn]>0).mean()*100:.0f}%")
    print(f"   BTC最大单日跌 {xx.min()*100:+.2f}% ({xx.idxmin().date()}) 当日策略 {rr.loc[xx.idxmin()]*100:+.3f}%")
    m=pd.DataFrame({"strat":rr,"btc":xx}).resample("MS").sum()
    print("   月度: " + "  ".join(f"{i.strftime('%m')}月 策略{v.strat*100:+.1f}%/BTC{v.btc*100:+.1f}%" for i,v in m.iterrows()))
    sh=t[t.is_short]; lo=t[~t.is_short]
    print(f"   方向: 空 {len(sh)} 笔 {sh.profit_abs.sum():+.2f} U   多 {len(lo)} 笔 {lo.profit_abs.sum():+.2f} U")
    bn=t[t.pair.str.startswith(("BTC/","ETH/"))]
    print(f"   BTC/ETH 单: {len(bn)} 笔 {bn.profit_abs.sum():+.2f} U")
    print(f"   最赚 3 天: {[(i.strftime('%m-%d'),round(v,2)) for i,v in daily.nlargest(3).items()]}")
    print(f"   最亏 3 天: {[(i.strftime('%m-%d'),round(v,2)) for i,v in daily.nsmallest(3).items()]}")
    print()
