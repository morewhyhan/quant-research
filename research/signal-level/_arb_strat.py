"""期现套利策略级模拟：资金费择时 vs 一直持有。
口径：本金 C，现货名义 = C，永续做空等量 → delta 中性；不加杠杆
     收益 = (Δspot-Δperp)/entry_spot + Σ f_d*(perp_d/entry_spot) - 0.3% 往返
信号：过去 7 天平均资金费年化 = mean(f_7)*3*365；> th 进场，< th/2 出场
"""
import glob
import pandas as pd, numpy as np
SPOT_DIR="/tmp/arb/spot"; FUND_DIR="/tmp/arb/fund"; PERP_DIR="/mnt/d/crypto-data/binance-um-5m/futures"
COINS=["BTCUSDT","ETHUSDT","SOLUSDT","DOGEUSDT"]
FEE=0.003

def load_spot(sym,year):
    fs=sorted(glob.glob(f"{SPOT_DIR}/{sym}-1d-{year}-*.csv"))
    ds=[]
    for f in fs:
        d=pd.read_csv(f,header=None); d=d[pd.to_numeric(d[0],errors="coerce").notna()]; ds.append(d)
    if not ds: return None
    d=pd.concat(ds,ignore_index=True)
    ot=pd.to_numeric(d[0]); unit="us" if ot.iloc[0]>1e14 else "ms"
    d["t"]=pd.to_datetime(ot,unit=unit,utc=True).dt.floor("D"); d["spot"]=pd.to_numeric(d[4])
    return d[["t","spot"]].drop_duplicates("t").set_index("t").sort_index()

def load_perp(sym):
    d=pd.read_feather(f"{PERP_DIR}/{sym[:-4]}_USDT_USDT-5m-futures.feather")
    return d.set_index("date")["close"].resample("1D").last().dropna().to_frame("perp")

def load_fund(sym,year):
    f=f"{FUND_DIR}/{sym}-api{'' if year==2025 else '26'}.csv"
    d=pd.read_csv(f); d["t"]=pd.to_datetime(d.fundingTime,unit="ms",utc=True)
    return d.drop_duplicates("t").sort_values("t").set_index("t")["fundingRate"].astype(float)

def series(sym,year):
    sp=load_spot(sym,year); pp=load_perp(sym)
    if sp is None: return None
    df=sp.join(pp,how="inner").dropna()
    df=df[(df.index>=f"{year}-01-01")&(df.index<f"{year+1}-01-01")]
    fr=load_fund(sym,year); fd=fr.groupby(fr.index.floor("D")).sum()
    df["f"]=fd.reindex(df.index).fillna(0.0)
    df["ann7"]=df.f.rolling(7,min_periods=3).mean()*3*365
    return df

def strat(df,th=0.10):
    pos=False; ent=None; acc=0.0; trades=[]
    for t,r in df.iterrows():
        if not pos:
            if r.ann7>th: pos=True; ent=(t,r.spot,r.perp); acc=0.0
        else:
            acc += r.f * (r.perp/ent[1])            # 当日资金费
            if r.ann7 < th/2:
                ret=(r.spot-ent[1])/ent[1] - (r.perp-ent[2])/ent[1] + acc - FEE
                trades.append(dict(open=ent[0],close=t,days=(t-ent[0]).days,ret=ret))
                pos=False; ent=None
    if pos:
        t=df.index[-1]; r=df.iloc[-1]
        ret=(r.spot-ent[1])/ent[1]-(r.perp-ent[2])/ent[1]+acc-FEE
        trades.append(dict(open=ent[0],close=t,days=(t-ent[0]).days,ret=ret))
    return pd.DataFrame(trades)

def hold(df):
    sp0,pp0=df.spot.iloc[0],df.perp.iloc[0]
    fund=(df.f*(df.perp/sp0)).sum()
    return (df.spot.iloc[-1]-sp0)/sp0-(df.perp.iloc[-1]-pp0)/sp0+fund-FEE

for year in [2025,2026]:
    print("="*78); print(year)
    allt=[]
    for s in COINS:
        df=series(s,year)
        if df is None or len(df)<50: print(s,"no data"); continue
        T=strat(df)
        if T.empty: print(s,"no trades"); continue
        T["sym"]=s; allt.append(T)
        pf=T[T.ret>0].ret.sum()/abs(T[T.ret<0].ret.sum()) if (T.ret<0).any() else float("inf")
        comp=np.prod(1+T.ret.values)-1
        print("%-8s 择时 %2d 笔 胜率 %3.0f%% 均 %+.3f%% 合计 %+6.2f%% PF %5.2f 中位持仓 %3.0f 天 | 一直持有 %+6.2f%%" % (
            s,len(T),100*(T.ret>0).mean(),T.ret.mean()*100,comp*100,pf,T.days.median(),hold(df)*100))
    A=pd.concat(allt)
    print("合计 %d 笔 胜率 %.0f%% 均 %+.3f%% 组合(等权1/4) %+.2f%% PF %.2f 中位持仓 %.0f 天" % (
        len(A),100*(A.ret>0).mean(),A.ret.mean()*100,(np.prod(1+A.ret.values/4)-1)*100,
        A[A.ret>0].ret.sum()/abs(A[A.ret<0].ret.sum()),A.days.median()))
