import sqlite3, pandas as pd, numpy as np, os
OKX="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_combined/futures"
c=sqlite3.connect("file:/tmp/trades_e0v1e_v3_live.sqlite?mode=ro",uri=True)
t=pd.read_sql("select pair,close_date,close_profit_abs as pnl from trades where close_date is not null",c)
t["d"]=pd.to_datetime(t.close_date,utc=True).dt.floor("D")
daily=t.groupby("d")["pnl"].sum()
idx=pd.date_range(daily.index.min(),daily.index.max(),freq="1D",tz="UTC")
daily=daily.reindex(idx).fillna(0.0); eq=1000+daily.cumsum(); r=eq.pct_change().dropna()
pairs=sorted(set(t.pair)); rs=[]
for p in pairs:
    f=f"{OKX}/{p.split('/')[0]}_USDT_USDT-5m-futures.feather"
    if not os.path.exists(f): continue
    s=pd.read_feather(f,columns=["date","close"]).set_index("date")["close"].resample("1D").last()
    rs.append(s.reindex(r.index).pct_change())
R=pd.concat(rs,axis=1)
mx=R.max(axis=1); mn=R.min(axis=1)
up=(R>0.05).sum(axis=1); dn=(R<-0.05).sum(axis=1)
j=pd.concat([r,mx,mn,up,dn],axis=1,keys=["s","mx","mn","up5","dn5"]).dropna()
print("n",len(j),"币",R.shape[1])
for k in ["mx","mn","up5","dn5"]:
    print(f"  相关(策略日收益, {k}) {np.corrcoef(j.s,j[k])[0,1]:+.3f}")
print(f"  单币日涨>5% 的个数: 0个 {(j.up5==0).sum()}天 策略日均 {j.s[j.up5==0].mean()*100:+.3f}%")
for lo,hi in [(0,0),(1,2),(3,5),(6,20)]:
    m=(j.up5>=lo)&(j.up5<=hi)
    if m.sum(): print(f"  {lo}-{hi} 个: {m.sum()}天 策略日均 {j.s[m].mean()*100:+.3f}%  中位 {j.s[m].median()*100:+.3f}%")
print()
print("  最差 8 天(策略): ")
for i,v in j.s.nsmallest(8).items():
    print(f"    {i.date()} 策略{v*100:+.2f}%  当日最大单币涨 {j.mx[i]*100:+.1f}%  涨>5%个数 {int(j.up5[i])}  最大跌 {j.mn[i]*100:+.1f}%")
