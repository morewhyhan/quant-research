import sys
exec(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level/_arb_strat.py").read().split("for year in")[0])
def load_fund2(sym,year):
    suf={2024:"24",2025:"",2026:"26"}[year]
    d=pd.read_csv(f"{FUND_DIR}/{sym}-api{suf}.csv")
    d["t"]=pd.to_datetime(d.fundingTime,unit="ms",utc=True)
    return d.drop_duplicates("t").sort_values("t").set_index("t")["fundingRate"].astype(float)
def series2(sym,year):
    sp=load_spot(sym,year); pp=load_perp(sym)
    df=sp.join(pp,how="inner").dropna()
    df=df[(df.index>=f"{year}-01-01")&(df.index<f"{year+1}-01-01")]
    fr=load_fund2(sym,year); fd=fr.groupby(fr.index.floor("D")).sum()
    df["f"]=fd.reindex(df.index).fillna(0.0)
    df["ann7"]=df.f.rolling(7,min_periods=3).mean()*3*365
    return df
for s in ["BTCUSDT","ETHUSDT"]:
    df=series2(s,2024)
    print("%-8s 年化资金费 %5.1f%%  ann7中位 %5.1f%%  >10%% 天数 %3d/%d | 一直持有 %+6.2f%%" % (
        s, df.f.mean()*3*365*100, df.ann7.median()*100, (df.ann7>0.10).sum(), len(df), hold(df)*100))
