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
for s,y in [("BTCUSDT",2024),("ETHUSDT",2024),("BTCUSDT",2025),("ETHUSDT",2025),("BTCUSDT",2026)]:
    df=build(s,y); sp0,pp0=df.spot.iloc[0],df.perp.iloc[0]; sp1,pp1=df.spot.iloc[-1],df.perp.iloc[-1]
    fund=(df.f*df.perp/sp0).sum()
    basis=(sp1-sp0)/sp0-(pp1-pp0)/sp0
    print("%-8s %d spot %9.2f→%9.2f (%+6.1f%%) perp %9.2f→%9.2f (%+6.1f%%) | 资金费 %+6.2f%% 基差 %+6.2f%% 手续费 -0.30%% 合计 %+6.2f%% | 年化费率 %.1f%%" % (
        s,y,sp0,sp1,(sp1/sp0-1)*100,pp0,pp1,(pp1/pp0-1)*100,fund*100,basis*100,(fund+basis-0.003)*100, df.f.mean()*365*100))
