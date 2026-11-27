
import pandas as pd,numpy as np,glob,os
pool="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_pool/futures/"
full="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_full/futures/"
rows=[]
for f in sorted(glob.glob(pool+"*.feather"))[:200]:
    s=os.path.basename(f).split("-")[0].replace("_USDT_USDT","")
    d=pd.read_feather(f)
    d=d.sort_values("date")
    gap=d.date.diff().dt.total_seconds()/60
    jump=(d.close.pct_change().abs())
    rows.append((s,len(d),(gap>5.01).mean()*100,jump.max()*100,(jump>0.5).sum(),d.close.iloc[-1]))
df=pd.DataFrame(rows,columns=["sym","rows","gap_pct","maxjump","njump50","last"])
print(df.sort_values("maxjump",ascending=False).head(12).to_string(index=False))
print("\ngap>5min share: median %.2f%%  p90 %.2f%%  >10%% coins: %d"%(df.gap_pct.median(),df.gap_pct.quantile(.9),(df.gap_pct>10).sum()))
# compare BTC between pool and full on overlapping dates
b1=pd.read_feather(pool+"BTC_USDT_USDT-5m-futures.feather").set_index("date").close
b2=pd.read_feather(full+"BTC_USDT_USDT-5m-futures.feather").set_index("date").close
j=pd.concat([b1.rename("pool"),b2.rename("full")],axis=1).dropna()
print("\nBTC overlap",len(j),"max abs rel diff %.6f%%"%((j.pool/j.full-1).abs().max()*100))
