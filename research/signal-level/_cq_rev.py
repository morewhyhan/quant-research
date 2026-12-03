import os, glob, pandas as pd, numpy as np
SRC=["/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive/futures",
     "/mnt/d/crypto-data/okx_2026_union/futures"]
months=[pd.Timestamp(f"{y}-{m:02d}-01",tz="UTC") for y in (2025,2026) for m in range(1,13)]
months=[m for m in months if m<=pd.Timestamp("2026-11-01",tz="UTC")]
rows=[]
for d in SRC:
    files=sorted(glob.glob(d+"/*_USDT_USDT-5m-futures.feather"))
    print(d,len(files),flush=True)
    for i,f in enumerate(files):
        coin=os.path.basename(f).split("_USDT_USDT")[0]
        try: df=pd.read_feather(f,columns=["date","close","high","low","volume"])
        except Exception as e: print("ERR",coin,e); continue
        df["date"]=pd.to_datetime(df.date,utc=True); df=df.set_index("date").sort_index()
        r=df.close.pct_change()
        fwd=df.close.shift(-12)/df.close-1          # 1 小时后的收益
        fwd48=df.close.shift(-48)/df.close-1        # 4 小时后
        spike=(r.abs()>0.015)&(r.notna())
        for M in months:
            w=(df.index<M)&(df.index>=M-pd.Timedelta(days=30))
            if w.sum()<5000: continue
            ev=spike.values&w
            if ev.sum()<10: continue
            rr=r.values[ev]; f1=fwd.values[ev]; f4=fwd48.values[ev]
            ok=~np.isnan(f1)
            if ok.sum()<10: continue
            rows.append(dict(coin=coin,month=str(M.date()),n_ev=int(ok.sum()),
                rev1=float(np.mean(-np.sign(rr[ok])*f1[ok])),
                rev4=float(np.mean(-np.sign(rr[ok])*np.nan_to_num(f4[ok]))),
                cont1=float(np.mean(np.sign(rr[ok])*f1[ok])),
                spike_vol=float(np.nanstd(rr[ok]))))
        if (i+1)%50==0: print("..",i+1,flush=True)
t=pd.DataFrame(rows); t.to_feather("/mnt/d/crypto-data/coin_rev.ft")
print(t.shape); print(t.head())
