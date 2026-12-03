import os, glob, pandas as pd, numpy as np
A="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive/futures"
B="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_full/futures"
months=[pd.Timestamp(f"{y}-{m:02d}-01",tz="UTC") for y in (2025,2026) for m in range(1,13)]
months=[m for m in months if pd.Timestamp("2025-02-01",tz="UTC")<=m<=pd.Timestamp("2026-11-01",tz="UTC")]
btc=None
for d in (B,A):
    f=os.path.join(d,"BTC_USDT_USDT-5m-futures.feather")
    if os.path.exists(f):
        b=pd.read_feather(f,columns=["date","close"]); b["date"]=pd.to_datetime(b.date,utc=True)
        btc=b.set_index("date")["close"].resample("1D").last(); break
btc_r=btc.pct_change()
rows=[]
for d,tag in [(A,"arch"),(B,"full26")]:
    files=sorted(glob.glob(d+"/*_USDT_USDT-5m-futures.feather"))
    print(tag,len(files),flush=True)
    for i,f in enumerate(files):
        coin=os.path.basename(f).split("_USDT_USDT")[0]
        try: df=pd.read_feather(f,columns=["date","close","high","low","volume"])
        except Exception as e: print("ERR",coin,e); continue
        if len(df)==0: continue
        df["date"]=pd.to_datetime(df.date,utc=True); g=df.set_index("date").sort_index()
        dd=g.resample("1D").agg(close=("close","last"),high=("high","max"),low=("low","min"))
        dd["qv"]=(g["volume"]*g["close"]).resample("1D").sum()
        dd=dd.dropna()
        if len(dd)<40: continue
        r=dd.close.pct_change(); amp=(dd.high-dd.low)/dd.close
        for M in months:
            # 2025 months and 2026-01 -> archive; 2026-02.. -> 2026_full
            want = (tag=="arch" and M<=pd.Timestamp("2026-01-01",tz="UTC")) or (tag=="full26" and M>pd.Timestamp("2026-01-01",tz="UTC"))
            if not want: continue
            w=dd[dd.index<M].tail(30)
            if len(w)<20: continue
            rr=r[r.index<M].tail(30)
            cum=w.close.cummax()
            feat=dict(coin=coin,month=str(M.date()),src=tag,
                qv30=float(w.qv.mean()), qv_sd=float(w.qv.std()/max(w.qv.mean(),1)),
                vol30=float(rr.std()), ret30=float(w.close.iloc[-1]/w.close.iloc[0]-1),
                dd30=float((w.close/cum-1).min()), rng30=float((w.high.max()-w.low.min())/w.close.mean()),
                amp30=float(amp[amp.index<M].tail(30).mean()),
                spike30=float((rr.abs()>0.10).mean()), px=float(w.close.iloc[-1]))
            j=rr.index.intersection(btc_r.index)
            feat["beta_btc"]=float(np.corrcoef(rr.reindex(j).values,btc_r.reindex(j).values)[0,1]) if len(j)>10 else np.nan
            rows.append(feat)
        if (i+1)%100==0: print("..",i+1,flush=True)
t=pd.DataFrame(rows)
print(t.groupby("month").qv30.median().round(-3).to_string())
t.to_feather("/mnt/d/crypto-data/coin_feat2.ft"); print("rows",len(t))
