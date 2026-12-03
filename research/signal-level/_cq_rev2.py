import os, glob, pandas as pd, numpy as np
B="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_full/futures"
months=[pd.Timestamp(f"{y}-{m:02d}-01",tz="UTC") for y in (2026,) for m in range(1,13)]
months=[m for m in months if m<=pd.Timestamp("2026-11-01",tz="UTC")]
rows=[]
files=sorted(glob.glob(B+"/*_USDT_USDT-5m-futures.feather"))
print("files",len(files),flush=True)
for i,f in enumerate(files):
    coin=os.path.basename(f).split("_USDT_USDT")[0]
    try: df=pd.read_feather(f,columns=["date","close"])
    except Exception as e: print("ERR",coin,e); continue
    if len(df)==0: continue
    df["date"]=pd.to_datetime(df.date,utc=True); g=df.set_index("date").sort_index()
    r=g.close.pct_change(); fwd=g.close.shift(-12)/g.close-1; fwd48=g.close.shift(-48)/g.close-1
    spike=(r.abs()>0.015)&r.notna()
    for M in months:
        w=(g.index<M)&(g.index>=M-pd.Timedelta(days=30))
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
    if (i+1)%100==0: print("..",i+1,flush=True)
t0=pd.read_feather("/mnt/d/crypto-data/coin_rev.ft")
t0=t0[t0.month<"2026-02-01"]
t=pd.concat([t0,pd.DataFrame(rows)],ignore_index=True)
t.to_feather("/mnt/d/crypto-data/coin_rev2.ft"); print(t.shape)
print(t.groupby(t.month.str[:7]).size().to_string())
