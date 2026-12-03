import os, glob, pandas as pd, numpy as np
OUT="/mnt/d/crypto-data/coin_feat.ft"
SRC=[("/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive/futures","okx"),
     ("/mnt/d/crypto-data/okx_2026_union/futures","okx")]
rows=[]
btc=None
for d,tag in SRC[:1]:
    f=os.path.join(d,"BTC_USDT_USDT-5m-futures.feather")
    if os.path.exists(f):
        b=pd.read_feather(f); b["date"]=pd.to_datetime(b.date,utc=True)
        btc=b.set_index("date")["close"].resample("1D").last()
print("btc days",len(btc))
months=[pd.Timestamp(f"{y}-{m:02d}-01",tz="UTC") for y in (2025,2026) for m in range(1,13)]
months=[m for m in months if m<=pd.Timestamp("2026-11-01",tz="UTC")]
btc_r=btc.pct_change()
for d,tag in SRC:
    files=sorted(glob.glob(os.path.join(d,"*_USDT_USDT-5m-futures.feather")))
    print(d,len(files),flush=True)
    for i,f in enumerate(files):
        coin=os.path.basename(f).split("_USDT_USDT")[0]
        try:
            df=pd.read_feather(f)
        except Exception as e:
            print("ERR",coin,e); continue
        df["date"]=pd.to_datetime(df.date,utc=True)
        g=df.set_index("date")
        qv=(g["volume"]*g["close"]).resample("1D").sum()
        dd=g.resample("1D").agg(close=("close","last"),high=("high","max"),low=("low","min"))
        dd["qv"]=qv
        dd=dd.dropna()
        if len(dd)<40: continue
        r=dd.close.pct_change()
        amp=(dd.high-dd.low)/dd.close
        up=dd.high-dd[["close"]].join(dd[["open"]] if "open" in dd else None).max(axis=1) if False else None
        for M in months:
            w=dd[dd.index<M].tail(30)
            if len(w)<20: continue
            rr=r[r.index<M].tail(30)
            base=w.close.iloc[0]
            cum=w.close.cummax()
            feats=dict(coin=coin,month=str(M.date()),
                qv30=float(w.qv.mean()), qv_sd=float(w.qv.std()/max(w.qv.mean(),1)),
                vol30=float(rr.std()), ret30=float(w.close.iloc[-1]/base-1),
                dd30=float((w.close/cum-1).min()), rng30=float((w.high.max()-w.low.min())/w.close.mean()),
                amp30=float(amp[amp.index<M].tail(30).mean()),
                spike30=float((rr.abs()>0.10).mean()), age_days=int((dd.index<M).sum()),
                px=float(w.close.iloc[-1]))
            j=rr.index.intersection(btc_r.index)
            feats["beta_btc"]=float(np.corrcoef(rr.reindex(j).values, btc_r.reindex(j).values)[0,1]) if len(j)>10 else np.nan
            rows.append(feats)
        if (i+1)%40==0: print("..",i+1,flush=True)
t=pd.DataFrame(rows)
t.to_feather(OUT); print(t.shape); print(t.head())
