import sqlite3, pandas as pd, numpy as np, os
_f=pd.read_feather("/tmp/btc_okx_daily.feather")
BTC=_f["close"].copy(); BTC.index=pd.to_datetime(_f.index,utc=True)
OKX="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_combined/futures"
def load(db):
    c=sqlite3.connect(f"file:{db}?mode=ro",uri=True)
    t=pd.read_sql("select pair,open_date,close_date,is_short,close_profit_abs as pnl,close_profit,stake_amount,exit_reason from trades where close_date is not null order by close_date",c)
    t["close_date"]=pd.to_datetime(t["close_date"],utc=True); t["open_date"]=pd.to_datetime(t["open_date"],utc=True)
    return t
def altidx(pairs, idx):
    rs=[]
    for p in pairs:
        b=p.split("/")[0]; f=f"{OKX}/{b}_USDT_USDT-5m-futures.feather"
        if not os.path.exists(f): continue
        s=pd.read_feather(f,columns=["date","close"]).set_index("date")["close"].resample("1D").last()
        rs.append(s.reindex(idx).pct_change())
    if not rs: return None
    return pd.concat(rs,axis=1).mean(axis=1)
for db,label,start in [("/tmp/trades_f40scaled_live.sqlite","F40SCALED(288.74起)",288.74),
                       ("/tmp/trades_e0v1e_v3_live.sqlite","v3 动态(1000起)",1000.0)]:
    t=load(db); t["d"]=t["close_date"].dt.floor("D")
    daily=t.groupby("d")["pnl"].sum()
    idx=pd.date_range(daily.index.min(),daily.index.max(),freq="1D",tz="UTC")
    daily=daily.reindex(idx).fillna(0.0); eq=start+daily.cumsum()
    r=eq.pct_change().dropna()
    A=altidx(sorted(set(t.pair)), r.index)
    j=pd.concat([r,BTC.pct_change().reindex(r.index), (A if A is not None else pd.Series(index=r.index,dtype=float))],axis=1,keys=["s","btc","alt"]).dropna(subset=["s","btc"])
    print(f"== {label} {t.close_date.min().date()}~{t.close_date.max().date()} {len(t)}笔 净{t.pnl.sum():+.1f}U")
    def cc(x,name):
        k=j.dropna(subset=[x]); 
        if len(k)<5: print(f"   vs {name}: 样本不足"); return
        c=np.corrcoef(k.s,k[x])[0,1]
        print(f"   vs {name}: 相关 {c:+.3f} beta {np.polyfit(k[x],k.s,1)[0]:+.3f} n={len(k)}")
    cc("btc","BTC"); 
    if j.alt.notna().sum()>5: cc("alt","山寨等权")
    up=j.btc>0; dn=j.btc<0
    print(f"   BTC涨 {up.sum()}天 累计 {j.s[up].sum()*100:+.2f}%  |  BTC跌 {dn.sum()}天 累计 {j.s[dn].sum()*100:+.2f}%")
    if j.alt.notna().sum()>5:
        au=j.alt>0; ad=j.alt<0
        print(f"   山寨涨 {au.sum()}天 累计 {j.s[au].sum()*100:+.2f}%  |  山寨跌 {ad.sum()}天 累计 {j.s[ad].sum()*100:+.2f}%")
    m=pd.DataFrame({"s":j.s,"btc":j.btc,"alt":j.alt}).resample("MS").sum()
    print("   " + " | ".join(f"{i.strftime('%Y-%m')} 策{v.s*100:+.0f}% BTC{v.btc*100:+.0f}%" + (f" 山寨{v.alt*100:+.0f}%" if pd.notna(v.alt) else "") for i,v in m.iterrows()))
    sh=t.loc[t.is_short==1]; lo=t.loc[t.is_short==0]
    print(f"   空 {len(sh)}笔 {sh.pnl.sum():+.1f}U | 多 {len(lo)}笔 {lo.pnl.sum():+.1f}U")
    print()
