import pandas as pd, numpy as np, json, os, glob
lt=json.load(open("/mnt/d/crypto-data/okx_listtime.json"))
lt={k:int(v["listTime"])/1000 for k,v in lt.items() if v.get("listTime")}
feat=pd.read_feather("/mnt/d/crypto-data/coin_feat.ft")
feat["M"]=pd.to_datetime(feat.month,utc=True)
feat["age_true"]=[ (m.value/1e9 - lt.get(c,np.nan))/86400 for c,m in zip(feat.coin,feat["M"]) ]
# fallback: first bar date in archives
first={}
for d in ["/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive/futures","/mnt/d/crypto-data/okx_2026_union/futures"]:
    for f in glob.glob(d+"/*_USDT_USDT-5m-futures.feather"):
        c=os.path.basename(f).split("_USDT_USDT")[0]
        try:
            df=pd.read_feather(f,columns=["date"])
        except Exception: continue
        t0=pd.to_datetime(df.date.iloc[0],utc=True).value/1e9
        first[c]=min(first.get(c,1e18),t0)
feat["age_fb"]=[(m.value/1e9-first.get(c,np.nan))/86400 for c,m in zip(feat.coin,feat["M"])]
feat["age_use"]=feat.age_true.fillna(feat.age_fb)
feat.to_feather("/mnt/d/crypto-data/coin_feat_age.ft")
print("rows",len(feat),"age_true known",feat.age_true.notna().sum(),"fallback used",feat.age_true.isna().sum())
print(feat[["coin","month","age_use"]].head(3).to_string())
s=[]
for fn in ["path_okx_2025_sig","path_okx_2026_sig"]:
    d=pd.read_feather(f"/mnt/d/crypto-data/sigval/{fn}.ft"); d["entry_time"]=pd.to_datetime(d.entry_time,utc=True); s.append(d)
s=pd.concat(s,ignore_index=True); s["coin"]=s.pair.str.replace("/USDT:USDT","",regex=False); s["month"]=s.entry_time.dt.strftime("%Y-%m-01")
d=s.merge(feat[["coin","month","age_use","qv30","vol30"]],on=["coin","month"],how="inner")
d["year"]=d.entry_time.dt.year
print("joined",len(d))
bins=[0,30,60,90,180,365,730,9999]
d["b"]=pd.cut(d.age_use,bins,right=False)
for yr in (2025,2026):
    g=d[d.year==yr]; t=g.groupby("b",observed=True).net.agg(["mean","size"])
    print("\n%d true listing age:"%yr)
    for i,r in t.iterrows(): print("  %-12s n=%5d EV %+.3f%%"%(str(i),r["size"],r["mean"]*100))
    v=g[["age_use","net"]].dropna()
    from scipy.stats import spearmanr
    print("  IC(age) %+.3f"%spearmanr(v.age_use,v.net).statistic)
