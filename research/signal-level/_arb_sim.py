"""期现套利（现货多 + 永续空）2025 全年模拟。
口径：C=1000 本金全部买现货，同时做空等量永续（数量 q 相同 → delta 中性）。
  盈亏 = q*[(spot_t-spot_0) - (perp_t-perp_0)] + 资金费 - 手续费
  资金费：每日 3 次结算，f_i * q * perp_t（f>0 时空头收钱）
  手续费：现货 taker 0.1%/边，永续 taker 0.05%/边（币安 VIP0 公开费率）
  杠杆版 k：现货名义 k*C，其中 (k-1)*C 借入，年化 8%
"""
import glob, os
import pandas as pd, numpy as np

SPOT_DIR="/tmp/arb/spot"; FUND_DIR="/tmp/arb/fund"; PERP_DIR="/mnt/d/crypto-data/binance-um-5m/futures"
COINS=["BTCUSDT","ETHUSDT","SOLUSDT","DOGEUSDT"]

def load_spot(sym):
    fs=sorted(glob.glob(f"{SPOT_DIR}/{sym}-1d-2025-*.csv"))
    ds=[]
    for f in fs:
        d=pd.read_csv(f,header=None)
        d=d[pd.to_numeric(d[0],errors="coerce").notna()]
        ds.append(d)
    d=pd.concat(ds,ignore_index=True)
    ot=pd.to_numeric(d[0]); unit="us" if ot.iloc[0]>1e14 else "ms"
    d["t"]=pd.to_datetime(ot,unit=unit,utc=True).dt.floor("D")
    d["spot"]=pd.to_numeric(d[4])
    return d[["t","spot"]].drop_duplicates("t").set_index("t").sort_index()

def load_perp(sym):
    d=pd.read_feather(f"{PERP_DIR}/{sym[:-4]}_USDT_USDT-5m-futures.feather")
    d=d[d.date.dt.year==2025]
    return d.set_index("date")["close"].resample("1D").last().dropna().to_frame("perp")

def load_fund(sym):
    f=f"{FUND_DIR}/{sym}-api.csv"
    d=pd.read_csv(f)
    d["t"]=pd.to_datetime(d.fundingTime,unit="ms",utc=True)
    return d.drop_duplicates("t").sort_values("t").set_index("t")["fundingRate"].astype(float)

def run(sym,k=1.0,borrow=0.08,C=1000.0):
    df=load_spot(sym).join(load_perp(sym),how="inner").dropna()
    df=df[(df.index>="2025-01-01")&(df.index<"2026-01-01")]
    fr=load_fund(sym)
    fd=fr.groupby(fr.index.floor("D")).sum().reindex(df.index).fillna(0.0)
    sp0,pp0=df.spot.iloc[0],df.perp.iloc[0]
    N=k*C; q=N/sp0
    fund=(fd*q*df.perp).cumsum()
    basis=q*((df.spot-sp0)-(df.perp-pp0))
    fee=N*(0.0015)
    days=(df.index-df.index[0]).days.values
    interest=(k-1)*C*borrow*days/365.0
    pnl=basis+fund-fee-interest
    eq=C+pnl
    eq.iloc[-1]=C+pnl.iloc[-1]-fee
    d=eq.diff().dropna()
    pf=d[d>0].sum()/abs(d[d<0].sum()) if (d<0).any() else float("inf")
    return dict(sym=sym,k=k,ret=eq.iloc[-1]/C-1,mdd=(1-eq/eq.cummax()).max(),pf=pf,
                basis=basis.iloc[-1],fund=fund.iloc[-1],fee=2*fee,interest=interest[-1],
                win=(d>0).mean(),worst=d.min()/C,eq=eq,days=len(df),
                spot_dd=(1-df.spot/df.spot.cummax()).max())

rows=[]
for s in COINS:
    r=run(s); rows.append(r)
    print("%-8s 净收益 %+7.2f%%  PF %5.2f  最大回撤 %5.2f%%  | 现货腿DD %5.1f%% | 资金费 %+8.2f  基差 %+7.2f  手续费 %5.2f  胜日 %.0f%%  最差日 %+.2f%%" % (
        s, r["ret"]*100, r["pf"], r["mdd"]*100, r["spot_dd"]*100, r["fund"], r["basis"], r["fee"], r["win"]*100, r["worst"]*100))
