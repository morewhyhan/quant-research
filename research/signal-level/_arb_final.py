import pandas as pd, numpy as np, glob
SPOT_DIR="/tmp/arb/spot"; FUND_DIR="/tmp/arb/fund"; PERP_DIR="/mnt/d/crypto-data/binance-um-5m/futures"
SUF={2024:"24",2025:"",2026:"26"}
def load_spot(sym,year):
    fs=sorted(glob.glob(f"{SPOT_DIR}/{sym}-1d-{year}-*.csv")); ds=[]
    for f in fs:
        d=pd.read_csv(f,header=None); d=d[pd.to_numeric(d[0],errors="coerce").notna()]; ds.append(d)
    d=pd.concat(ds,ignore_index=True); ot=pd.to_numeric(d[0]); unit="us" if ot.iloc[0]>1e14 else "ms"
    d["t"]=pd.to_datetime(ot,unit=unit,utc=True).dt.floor("D"); d["spot"]=pd.to_numeric(d[4])
    return d[["t","spot"]].drop_duplicates("t").set_index("t").sort_index()
def load_perp(sym):
    d=pd.read_feather(f"{PERP_DIR}/{sym[:-4]}_USDT_USDT-5m-futures.feather")
    return d.set_index("date")["close"].resample("1D").last().dropna().to_frame("perp")
def load_fund(sym,year):
    d=pd.read_csv(f"{FUND_DIR}/{sym}-api{SUF[year]}.csv"); d["t"]=pd.to_datetime(d.fundingTime,unit="ms",utc=True)
    return d.drop_duplicates("t").sort_values("t").set_index("t")["fundingRate"].astype(float)
def build(sym,year):
    df=load_spot(sym,year).join(load_perp(sym),how="inner").dropna()
    df=df[(df.index>=f"{year}-01-01")&(df.index<f"{year+1}-01-01")]
    fr=load_fund(sym,year); fd=fr.groupby(fr.index.floor("D")).sum()
    df["f"]=fd.reindex(df.index).fillna(0.0); return df
def path(df,k=1.0,borrow=0.08):
    sp0,pp0=df.spot.iloc[0],df.perp.iloc[0]
    basis=(df.spot-sp0)/sp0-(df.perp-pp0)/sp0
    fund=(df.f*df.perp/sp0).cumsum()
    days=(df.index-df.index[0]).days.values
    return 1+k*(basis+fund)-k*0.003-(k-1)*borrow*days/365.0
def pfdd(e):
    d=e.diff().dropna()
    pf=d[d>0].sum()/abs(d[d<0].sum()) if (d<0).any() else float("inf")
    return pf,(1-e/e.cummax()).max()
print("%-8s %5s %8s %9s %8s %8s %9s %8s %8s %8s" % ("币","年","费率年化","1x收益","1x DD","日PF","3x收益","3x DD","5x收益","最差月"))
for year in [2024,2025,2026]:
    coins=["BTCUSDT","ETHUSDT"] if year==2024 else ["BTCUSDT","ETHUSDT","SOLUSDT","DOGEUSDT"]
    for s in coins:
        df=build(s,year)
        if df is None or len(df)<100: continue
        e1=path(df,1); e3=path(df,3); e5=path(df,5)
        p1,d1=pfdd(e1); _,d3=pfdd(e3)
        m=e1.resample("MS").last().diff().dropna()
        print("%-8s %5d %7.1f%% %8.2f%% %7.2f%% %8.2f %8.2f%% %7.2f%% %8.2f%% %+7.2f%%" % (
            s,year,df.f.mean()*365*100,(e1.iloc[-1]-1)*100,d1*100,p1,(e3.iloc[-1]-1)*100,d3*100,(e5.iloc[-1]-1)*100,m.min()*100))
    print()
# 等权组合
print("等权 4 币组合:")
for year in [2025,2026]:
    es=[]
    for s in ["BTCUSDT","ETHUSDT","SOLUSDT","DOGEUSDT"]:
        df=build(s,year); es.append(path(df,1))
    E=pd.concat(es,axis=1).mean(axis=1)
    p,d=pfdd(E)
    print("  %d 收益 %+.2f%% 最大回撤 %.2f%% 日PF %.2f 胜日 %.0f%%" % (year,(E.iloc[-1]-1)*100,d*100,p,(E.diff().dropna()>0).mean()*100))
