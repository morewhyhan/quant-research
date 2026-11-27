import json,zipfile,glob,io,os
import pandas as pd, numpy as np
FUT="/mnt/d/crypto-data/binance-um-5m/futures"
def sym(p): return p.split("/")[0]+"_USDT_USDT"
def daily(s):
    f=f"{FUT}/{s}-5m-futures.feather"
    if not os.path.exists(f): return None
    x=pd.read_feather(f,columns=["date","close"]).set_index("date")["close"]
    return x.resample("1D").last()
def load(z):
    with zipfile.ZipFile(z) as f:
        d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
        w=pd.read_feather(io.BytesIO(f.read([n for n in f.namelist() if "wallet" in n][0])))
    st=d["strategy"]; st=st.get("trades") and st or st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
    return pd.DataFrame(st["trades"]), w
def run(z,tag):
    tr,w=load(z)
    eq=w.assign(date=pd.to_datetime(w.date,utc=True)).set_index("date")["total_quote"].resample("1D").last().dropna()
    r=eq.pct_change().dropna()
    btc=daily("BTC_USDT_USDT").reindex(r.index)
    pairs=sorted(set(tr.pair))
    rs=[]
    for p in pairs:
        x=daily(sym(p))
        if x is None: continue
        rs.append(x.reindex(r.index).pct_change())
    R=pd.concat(rs,axis=1)
    A=R.mean(axis=1); mx=R.max(axis=1); mn=R.min(axis=1)
    up5=(R>0.05).sum(axis=1); dn5=(R<-0.05).sum(axis=1)
    j=pd.concat([r,btc.pct_change(),A,mx,mn,up5,dn5],axis=1,keys=["s","btc","alt","mx","mn","up5","dn5"]).dropna(subset=["s","btc"])
    print(f"== {tag}  n={len(j)}天  币={R.shape[1]}  总收益 {(eq.iloc[-1]/eq.iloc[0]-1)*100:+.0f}%  BTC {(j.btc.add(1).prod()-1)*100:+.0f}%")
    def c(x):
        k=j.dropna(subset=[x]); return np.corrcoef(k.s,k[x])[0,1]
    print(f"   相关: BTC {c('btc'):+.3f}  山寨 {c('alt'):+.3f}  单币最大涨 {c('mx'):+.3f}  最大跌 {c('mn'):+.3f}  涨>5%个数 {c('up5'):+.3f}")
    for nm,col in [("BTC","btc"),("山寨","alt")]:
        k=j.dropna(subset=[col]); u=k[k[col]>0]; dd=k[k[col]<0]
        print(f"   {nm}涨 {len(u)}天 累计 {(1+u.s).prod()-1:+.1%}  |  {nm}跌 {len(dd)}天 累计 {(1+dd.s).prod()-1:+.1%}")
    for lo,hi in [(0,0),(1,2),(3,5),(6,20),(21,999)]:
        m=(j.up5>=lo)&(j.up5<=hi)
        if m.sum(): print(f"   当日涨>5%的币 {lo}-{hi} 个: {m.sum()}天 策略日均 {j.s[m].mean()*100:+.3f}%  合计 {(1+j.s[m]).prod()-1:+.1%}")
    print("   最差 6 天:")
    for i,v in j.s.nsmallest(6).items():
        print(f"     {i.date()} 策{v*100:+.2f}%  BTC{j.btc[i]*100:+.1f}%  山寨{j.alt[i]*100:+.1f}%  最大单币{j.mx[i]*100:+.0f}%  涨>5%个数 {int(j.up5[i])}")
    print()
run("/mnt/d/crypto-data/bt_fin_2025-2026-11-19_04-24-59.zip","2025 全年 (F40_FINAL)")
run(sorted(glob.glob("/mnt/d/crypto-data/bt_fin_2026/*.zip"))[-1],"2026 全年 (F40_FINAL)")
