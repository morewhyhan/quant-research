import os, pandas as pd
SRC="/mnt/d/crypto-data/binance-um-5m/futures"
OUT="/mnt/d/crypto-data/nfi25maj/futures"
os.makedirs(OUT, exist_ok=True)
pairs=["BTC","ETH","SOL","XRP","ADA","DOGE","AVAX","LINK","BNB","TON"]
agg={"open":"first","high":"max","low":"min","close":"last","volume":"sum"}
end=pd.Timestamp("2026-01-02", tz="UTC")
for base in pairs:
    f=os.path.join(SRC, f"{base}_USDT_USDT-5m-futures.feather")
    if not os.path.exists(f):
        print("MISSING", base); continue
    d=pd.read_feather(f)
    dd=d.set_index("date")
    hourly=dd.resample("1h", label="left", closed="left").agg(agg).dropna(subset=["open"]).reset_index()
    fourh=dd.resample("4h", label="left", closed="left").agg(agg).dropna(subset=["open"]).reset_index()
    daily=dd.resample("1D", label="left", closed="left").agg(agg).dropna(subset=["open"]).reset_index()
    name=f"{base}_USDT_USDT"
    for days, df, tf in ((3, d, "5m"), (12, hourly, "1h"), (42, fourh, "4h"), (245, daily, "1d")):
        a=pd.Timestamp("2025-01-01", tz="UTC") - pd.Timedelta(days=days)
        sl=df[(df["date"]>=a)&(df["date"]<end)]
        if len(sl):
            sl.reset_index(drop=True).to_feather(os.path.join(OUT, f"{name}-{tf}-futures.feather"))
    print("done", base, len(dd), flush=True)
print("files", len(os.listdir(OUT)))